"""Version ranges for the plugin registry. See spec.md for the rules."""
import re

_VERSION = re.compile(
    r"^v?(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)
_COMPARATOR = re.compile(r"^(<=|>=|<|>|=|\^|~)?\s*(\S+)$")


def parse_version(text):
    """Return (major, minor, patch, prerelease_tuple). Build metadata is dropped. Raises ValueError."""
    m = _VERSION.match(text.strip())
    if not m:
        raise ValueError(f"invalid version: {text!r}")
    pre = tuple(int(p) if p.isdigit() else p for p in m.group(4).split(".")) if m.group(4) else ()
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), pre


def _cmp_pre(a, b):
    if a == b:
        return 0
    if not a:
        return 1  # a release is higher than any prerelease of the same version
    if not b:
        return -1
    for x, y in zip(a, b):
        if x == y:
            continue
        if isinstance(x, int) and isinstance(y, int):
            return -1 if x < y else 1
        if isinstance(x, int):
            return -1  # numeric identifiers sort before alphanumeric ones
        if isinstance(y, int):
            return 1
        return -1 if x < y else 1
    return -1 if len(a) < len(b) else 1


def compare(a, b):
    """Compare two version strings: -1, 0 or 1."""
    va, vb = parse_version(a), parse_version(b)
    if va[:3] != vb[:3]:
        return -1 if va[:3] < vb[:3] else 1
    return _cmp_pre(va[3], vb[3])


def _bump(v, part):
    major, minor, patch, _ = v
    if part == 0:
        return (major + 1, 0, 0, ())
    if part == 1:
        return (major, minor + 1, 0, ())
    return (major, minor, patch + 1, ())


def _expand(op, v):
    """Translate one comparator into a list of (op, version_tuple) primitives."""
    if op in ("", "="):
        return [("=", v)]
    if op == "^":
        if v[0] > 0:
            upper = _bump(v, 0)
        elif v[1] > 0:
            upper = _bump(v, 1)
        else:
            upper = _bump(v, 2)
        return [(">=", v), ("<", upper)]
    if op == "~":
        return [(">=", v), ("<", _bump(v, 1))]
    return [(op, v)]


def _cmp_tuple(a, b):
    if a[:3] != b[:3]:
        return -1 if a[:3] < b[:3] else 1
    return _cmp_pre(a[3], b[3])


def _test(op, have, want):
    c = _cmp_tuple(have, want)
    return {"=": c == 0, "<": c < 0, "<=": c <= 0, ">": c > 0, ">=": c >= 0}[op]


def _parse_set(text):
    tokens = re.findall(r"(?:<=|>=|<|>|=|\^|~)?\s*[^\s<>=^~]+", text.strip())
    if re.sub(r"\s+", "", text) != "".join(re.sub(r"\s+", "", t) for t in tokens):
        raise ValueError(f"invalid range: {text!r}")
    comps = []
    for tok in tokens:
        tok = tok.strip()
        if tok == "*":
            continue
        m = _COMPARATOR.match(tok)
        if not m:
            raise ValueError(f"invalid comparator: {tok!r}")
        op, ver = m.group(1) or "", parse_version(m.group(2))
        comps.append((op, ver))
    return comps


def satisfies(version, range_text):
    """True if `version` is inside `range_text`. Raises ValueError for an invalid version or range."""
    v = parse_version(version)
    for part in range_text.split("||"):
        comps = _parse_set(part)
        prims = [p for op, ver in comps for p in _expand(op, ver)]
        if not all(_test(op, v, want) for op, want in prims):
            continue
        if v[3] and not any(ver[3] and ver[:3] == v[:3] for _, ver in comps):
            continue  # prereleases only match when the set names a prerelease of the same version
        return True
    return False


def max_satisfying(versions, range_text):
    """The highest version string in `versions` that satisfies the range, or None. Invalid strings are skipped."""
    for chunk in range_text.split("||"):
        _parse_set(chunk)  # an invalid range raises here, before invalid versions are skipped
    best = None
    for s in versions:
        try:
            ok = satisfies(s, range_text)
        except ValueError:
            continue
        if ok and (best is None or compare(s, best) > 0):
            best = s
    return best
