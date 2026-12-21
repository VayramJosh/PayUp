from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, ROUND_UP

CENT = Decimal("0.01")  # the smallest unit we round to


def read_number(text, name, lowest, highest):
    """Turn typed text into a number, or explain what's wrong."""
    try:
        number = Decimal(text.strip())
    except InvalidOperation:  # happens for input like "abc" or ""
        raise ValueError(f"{name} must be a number.")

    # is_finite() rejects odd inputs such as "nan" or "infinity"
    if not number.is_finite() or not lowest <= number <= highest:
        raise ValueError(f"{name} must be between {lowest} and {highest}.")
    return number


def split_bill(cost_text, tip_text, size_text):
    """Take the three typed values and return the breakdown."""
    cost = read_number(cost_text, "Cost", CENT, 1_000_000_000)
    # An empty tip box counts as 0, and "20%" becomes "20"
    tip = read_number(tip_text.strip().rstrip("%") or "0", "Tip", 0, 1000)
    size = read_number(size_text, "Group size", 1, 10_000)
    if size != int(size):
        raise ValueError("Group size must be a whole number.")

    cost = cost.quantize(CENT, ROUND_HALF_UP)  # quantize = round
    service = (cost * tip / 100).quantize(CENT, ROUND_HALF_UP)
    total = cost + service
    # Round UP so the group never ends up a few cents short
    each = (total / size).quantize(CENT, ROUND_UP)

    # A dictionary: each result gets a label we can look up later
    return {"cost": cost, "service": service, "size": int(size),
            "total": total, "each": each}
