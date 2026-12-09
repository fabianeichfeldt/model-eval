def split_evenly(cents, parts):
    if isinstance(cents, bool) or isinstance(parts, bool):
        raise TypeError("cents and parts must be int")
    if not isinstance(cents, int) or not isinstance(parts, int):
        raise TypeError("cents and parts must be int")
    if parts < 1 or cents < 0:
        raise ValueError("parts must be >= 1 and cents >= 0")
    base, extra = divmod(cents, parts)
    return [base + 1 if i < extra else base for i in range(parts)]
