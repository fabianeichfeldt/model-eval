// Tallyfold customer rules: discounts, labels, codes and input validation.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Text.RegularExpressions;

namespace Tallyfold.Billing;

public sealed record Customer(string Id, string Name, int? LoyaltyYears, string? Region);

public static class Rules
{
    /// <summary>Loyalty discount in percent. Unknown loyalty (null) gets no discount.</summary>
    public static int LoyaltyDiscount(int? years)
    {
        if (years >= 5) return 10;
        if (years >= 2) return 5;
        if (years >= 0) return 1;
        if (years < 0) throw new ArgumentOutOfRangeException(nameof(years));
        return 0;
    }

    public static string Label(Customer c) => $"{c.Name} [{c.Region}] {c.LoyaltyYears}y";

    /// <summary>First three letters of the name (upper case) plus the last four characters of the id.</summary>
    public static string ShortCode(Customer c)
        => c.Name.Substring(0, 3).ToUpperInvariant() + c.Id.Substring(c.Id.Length - 4);

    public static int ParseQuantity(string text) => int.Parse(text, NumberStyles.Integer, CultureInfo.InvariantCulture);

    public static int TotalUnits(IEnumerable<int> quantities) => quantities.Sum();

    public static long AverageCents(IReadOnlyList<long> orders) => orders.Sum() / orders.Count;

    public static int CompareCodes(string a, string b) => Math.Sign(string.Compare(a, b, StringComparison.OrdinalIgnoreCase));

    public static IReadOnlyList<string> SortCodes(IEnumerable<string> codes)
        => codes.OrderBy(c => c, StringComparer.OrdinalIgnoreCase).ToList();

    public static string Share(int part, int whole)
        => ((double)part / whole).ToString("P1", CultureInfo.InvariantCulture);

    public static string Duration(TimeSpan t) => t.ToString("c", CultureInfo.InvariantCulture);

    public static bool IsPostcode(string s) => Regex.IsMatch(s, @"^\d{4,5}$");
}
