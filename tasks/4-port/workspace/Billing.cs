// Tallyfold billing core. Amounts are integer cents (long). Dates are calendar dates without time (DateOnly).
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;

namespace Tallyfold.Billing;

public sealed record BillingPeriod(DateOnly Start, DateOnly End)
{
    /// <summary>Number of days in the period. End is exclusive.</summary>
    public int Days => End.DayNumber - Start.DayNumber;
}

public sealed record InvoiceLine(
    string Sku, string Description, int Quantity, long UnitPriceCents, int DiscountPercent, long TotalCents);

public sealed record Invoice(
    string Number, DateOnly IssueDate, DateOnly DueDate, IReadOnlyList<InvoiceLine> Lines,
    long SubtotalCents, long TaxCents, long TotalCents);

public static class BillingMath
{
    /// <summary>
    /// Period n (0-based) of a subscription that started on <paramref name="anchor"/>. Always computed from the
    /// anchor so that month-end anchors do not drift (Jan 31 -> Feb 28 -> Mar 31).
    /// </summary>
    public static BillingPeriod Period(DateOnly anchor, int n)
    {
        if (n < 0) throw new ArgumentOutOfRangeException(nameof(n));
        return new BillingPeriod(anchor.AddMonths(n), anchor.AddMonths(n + 1));
    }

    /// <summary>Index of the period that contains <paramref name="day"/>.</summary>
    public static int PeriodIndex(DateOnly anchor, DateOnly day)
    {
        if (day < anchor) throw new ArgumentOutOfRangeException(nameof(day));
        int months = (day.Year - anchor.Year) * 12 + day.Month - anchor.Month;
        while (months > 0 && anchor.AddMonths(months) > day) months--;
        return months;
    }

    /// <summary>Share of an amount for <paramref name="usedDays"/> out of <paramref name="periodDays"/>.</summary>
    public static long ProrateCents(long amountCents, int usedDays, int periodDays)
    {
        if (periodDays <= 0) throw new ArgumentOutOfRangeException(nameof(periodDays));
        if (usedDays < 0 || usedDays > periodDays) throw new ArgumentOutOfRangeException(nameof(usedDays));
        return (long)Math.Round((decimal)amountCents * usedDays / periodDays);
    }

    /// <summary>
    /// Credit (a negative amount) for the unused rest of a period when a plan is cancelled on
    /// <paramref name="cancelDay"/>. The cancel day itself counts as unused.
    /// </summary>
    public static long UnusedCreditCents(long amountCents, BillingPeriod period, DateOnly cancelDay)
    {
        int used = Math.Clamp(cancelDay.DayNumber - period.Start.DayNumber, 0, period.Days);
        return -(amountCents - ProrateCents(amountCents, used, period.Days));
    }

    public static long DailyRateCents(long amountCents, int periodDays)
    {
        if (periodDays <= 0) throw new ArgumentOutOfRangeException(nameof(periodDays));
        return amountCents / periodDays;
    }

    public static long ApplyDiscount(long grossCents, int discountPercent)
    {
        if (discountPercent is < 0 or > 100) throw new ArgumentOutOfRangeException(nameof(discountPercent));
        return grossCents - grossCents * discountPercent / 100;
    }

    public static long TaxCents(long netCents, int ratePermille)
        => (long)Math.Round(netCents * ratePermille / 1000m, MidpointRounding.AwayFromZero);

    public static string FormatCents(long cents)
        => (cents / 100m).ToString("N2", CultureInfo.InvariantCulture);

    /// <summary>
    /// Payment terms: "NET&lt;days&gt;" (e.g. NET14, NET30) or "EOM" (last day of the month after the issue month).
    /// A due date on a weekend moves to the following Monday.
    /// </summary>
    public static DateOnly DueDate(DateOnly issueDate, string terms)
    {
        string t = terms.Trim().ToUpperInvariant();
        DateOnly due;
        if (t == "EOM")
        {
            due = new DateOnly(issueDate.Year, issueDate.Month, 1).AddMonths(2).AddDays(-1);
        }
        else if (t.StartsWith("NET") && int.TryParse(t.AsSpan(3), NumberStyles.None, CultureInfo.InvariantCulture, out int days))
        {
            due = issueDate.AddDays(days);
        }
        else
        {
            throw new FormatException($"unknown payment terms '{terms}'");
        }
        return due.DayOfWeek switch
        {
            DayOfWeek.Saturday => due.AddDays(2),
            DayOfWeek.Sunday => due.AddDays(1),
            _ => due,
        };
    }

    /// <summary>One fixed-width text line of an invoice, as printed on the PDF.</summary>
    public static string RenderLine(InvoiceLine l)
    {
        string discount = l.DiscountPercent > 0 ? $"-{l.DiscountPercent}%" : "";
        return $"{l.Sku,-10}{l.Quantity,5} x {FormatCents(l.UnitPriceCents),10} {discount,5} = {FormatCents(l.TotalCents),12}";
    }
}

public sealed class InvoiceBuilder
{
    private readonly List<(string Sku, string Description, int Quantity, long UnitPriceCents, int DiscountPercent)> _items = new();
    private readonly int _taxPermille;
    private readonly string _terms;

    public InvoiceBuilder(int taxPermille = 190, string terms = "NET30")
    {
        if (taxPermille < 0) throw new ArgumentOutOfRangeException(nameof(taxPermille));
        _taxPermille = taxPermille;
        _terms = terms;
    }

    public int Count => _items.Count;

    public InvoiceBuilder AddLine(string sku, string description, int quantity, long unitPriceCents, int discountPercent = 0)
    {
        if (string.IsNullOrWhiteSpace(sku)) throw new ArgumentException("sku is required", nameof(sku));
        if (discountPercent is < 0 or > 100) throw new ArgumentOutOfRangeException(nameof(discountPercent));
        _items.Add((sku.Trim().ToUpperInvariant(), description?.Trim() ?? "", quantity, unitPriceCents, discountPercent));
        return this;
    }

    public Invoice Build(DateOnly issueDate, int sequence)
    {
        if (sequence is < 1 or > 99999) throw new ArgumentOutOfRangeException(nameof(sequence));
        var lines = _items
            .GroupBy(i => (i.Sku, i.UnitPriceCents, i.DiscountPercent))
            .Select(g =>
            {
                int qty = g.Sum(i => i.Quantity);
                string desc = g.Select(i => i.Description).FirstOrDefault(d => d.Length > 0) ?? g.Key.Sku;
                long total = BillingMath.ApplyDiscount(qty * g.Key.UnitPriceCents, g.Key.DiscountPercent);
                return new InvoiceLine(g.Key.Sku, desc, qty, g.Key.UnitPriceCents, g.Key.DiscountPercent, total);
            })
            .Where(l => l.Quantity != 0)
            .OrderByDescending(l => l.TotalCents)
            .ThenBy(l => l.Sku, StringComparer.Ordinal)
            .ToList();

        long subtotal = lines.Sum(l => l.TotalCents);
        long tax = subtotal > 0 ? BillingMath.TaxCents(subtotal, _taxPermille) : 0;
        string number = $"INV-{issueDate.Year:D4}{issueDate.Month:D2}-{sequence:D5}";
        return new Invoice(number, issueDate, BillingMath.DueDate(issueDate, _terms), lines, subtotal, tax, subtotal + tax);
    }
}
