# vrange: version ranges for the plugin registry

`vrange.py` decides which plugin versions a host accepts. Public functions: `parse_version`, `compare`,
`satisfies`, `max_satisfying`.

## Versions

- Form: `MAJOR.MINOR.PATCH`, optionally followed by `-PRERELEASE` and/or `+BUILD`. An optional leading `v` is allowed
  (`v1.2.3` equals `1.2.3`). Surrounding whitespace is ignored.
- MAJOR, MINOR and PATCH are non-negative integers without leading zeros (`0` is fine, `01` is invalid). All three are
  required (`1.2` is invalid).
- PRERELEASE and BUILD are dot-separated identifiers made of `[0-9A-Za-z-]`; empty identifiers are invalid.
- Invalid versions raise `ValueError`.
- `parse_version(text)` returns `(major, minor, patch, prerelease)` where `prerelease` is a tuple of identifiers
  (numeric identifiers as `int`, others as `str`; empty tuple if none). Build metadata is dropped.

## Precedence (`compare(a, b)` returns -1, 0 or 1)

1. Compare MAJOR, MINOR, PATCH numerically, in that order.
2. If they are equal, a version without prerelease is **higher** than one with a prerelease (`1.0.0-rc.1 < 1.0.0`).
3. Two prereleases are compared identifier by identifier, left to right:
   - two numeric identifiers compare numerically (`alpha.2 < alpha.10`);
   - two alphanumeric identifiers compare in ASCII order (`alpha < beta`, `Beta < alpha`);
   - a numeric identifier is lower than an alphanumeric one (`1.0.0-1 < 1.0.0-alpha`);
   - if all shared identifiers are equal, the version with fewer identifiers is lower (`alpha < alpha.1`).
4. Build metadata is ignored: `1.0.0+a` and `1.0.0+b` compare equal.

## Ranges (`satisfies(version, range)`)

- A range is one or more **comparator sets** separated by `||`; it is satisfied if any set is satisfied.
- A comparator set is whitespace-separated comparators that must **all** hold.
- Comparators: `1.2.3` or `=1.2.3` (equal), `>1.2.3`, `>=1.2.3`, `<1.2.3`, `<=1.2.3`, `^1.2.3`, `~1.2.3`, and `*` (any).
  Whitespace between the operator and the version is allowed (`>= 1.2.3`).
- Caret allows changes that do not modify the left-most non-zero part:
  - `^1.2.3` means `>=1.2.3 <2.0.0`
  - `^0.2.3` means `>=0.2.3 <0.3.0`
  - `^0.0.3` means `>=0.0.3 <0.0.4`
- Tilde allows patch changes: `~1.2.3` means `>=1.2.3 <1.3.0`.
- An empty range or `*` matches every version without a prerelease.
- **Prerelease rule:** a version with a prerelease satisfies a comparator set only if, in addition, at least one
  comparator in that same set names a prerelease with the same MAJOR.MINOR.PATCH. So `1.3.0-beta` does not satisfy
  `>=1.2.0`, and `1.2.4-beta` does not satisfy `>=1.2.3-beta.1`, but `1.2.3-beta.2` satisfies `>=1.2.3-beta.1`.
- An invalid version or an invalid range (for example `>=` with no version, `1.2`, or a dangling operator) raises `ValueError`.

## `max_satisfying(versions, range)`

Returns the highest (by precedence) string from `versions` that satisfies the range, or `None`. Strings that are not
valid versions are skipped silently. The range itself must be valid (`ValueError` otherwise).
