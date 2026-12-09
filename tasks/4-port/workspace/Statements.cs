// Tallyfold account statements: payment import, references, weekly summaries, card fees.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;

namespace Tallyfold.Billing;

public sealed record Payment(string Reference, DateOnly Date, decimal Amount, string Payer);

public sealed record WeekSummary(string Week, int Count, decimal Total, decimal Largest);

public static class Statements
{
    /// <summary>
    /// Parses "date;payer;amount" lines (date yyyy-MM-dd, amount with '.' as decimal separator and at most two
    /// decimals; negative amounts are refunds). Blank lines and lines starting with '#' are ignored.
    /// </summary>
    public static IReadOnlyList<Payment> ParsePayments(string text)
    {
        var lines = text.Split('\n', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries);
        var result = new List<Payment>();
        foreach (var line in lines.Where(l => !l.StartsWith('#')))
        {
            var parts = line.Split(';', StringSplitOptions.TrimEntries);
            if (parts.Length != 3) throw new FormatException($"expected date;payer;amount: {line}");
            var date = DateOnly.ParseExact(parts[0], "yyyy-MM-dd", CultureInfo.InvariantCulture);
            var amount = decimal.Parse(parts[2], NumberStyles.AllowLeadingSign | NumberStyles.AllowDecimalPoint,
                CultureInfo.InvariantCulture);
            if (amount != decimal.Round(amount, 2)) throw new FormatException($"more than two decimals: {line}");
            result.Add(new Payment(Reference(parts[1], date), date, amount, parts[1]));
        }
        return result;
    }

    /// <summary>Bank transfer reference: payment date plus a two-digit check number derived from the payer name.</summary>
    public static string Reference(string payer, DateOnly date)
    {
        int h = 17;
        foreach (char c in payer.ToUpperInvariant())
        {
            h = unchecked(h * 31 + c);
        }
        int check = Math.Abs(h % 97);
        return $"{date.Year:D4}{date.Month:D2}{date.Day:D2}-{check:D2}";
    }

    /// <summary>Card fee: 1.4% of the amount plus 0.25, rounded to cents, at most 5.00. Refunds have no fee.</summary>
    public static decimal CardFee(decimal amount)
        => amount <= 0 ? 0m : Math.Min(5.00m, Math.Round(amount * 0.014m + 0.25m, 2));

    /// <summary>Incoming payments (refunds excluded) per ISO-8601 week, oldest week first.</summary>
    public static IReadOnlyList<WeekSummary> Weekly(IEnumerable<Payment> payments)
        => payments
            .Where(p => p.Amount > 0)
            .GroupBy(p => (Year: ISOWeek.GetYear(p.Date.ToDateTime(TimeOnly.MinValue)),
                           Week: ISOWeek.GetWeekOfYear(p.Date.ToDateTime(TimeOnly.MinValue))))
            .OrderBy(g => g.Key.Year).ThenBy(g => g.Key.Week)
            .Select(g => new WeekSummary($"{g.Key.Year}-W{g.Key.Week:D2}", g.Count(), g.Sum(p => p.Amount), g.Max(p => p.Amount)))
            .ToList();

    /// <summary>The one payment with this reference.</summary>
    public static Payment ByReference(IEnumerable<Payment> payments, string reference)
        => payments.Single(p => p.Reference == reference);

    /// <summary>The largest refund (the most negative amount).</summary>
    public static decimal LargestRefund(IEnumerable<Payment> payments)
        => payments.Where(p => p.Amount < 0).Min(p => p.Amount);

    /// <summary>Pages of at most <paramref name="size"/> payments, newest first.</summary>
    public static IReadOnlyList<Payment[]> Pages(IEnumerable<Payment> payments, int size)
        => payments.OrderByDescending(p => p.Date).Chunk(size).ToList();
}
