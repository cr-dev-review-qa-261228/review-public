"""Track how many books a reader can still check out."""

def remaining_slots(limit: int, checked_out: int) -> int:
    """Return the unused slots, clamped to zero if a new limit is exceeded.

    >>> remaining_slots(5, 3)
    2
    >>> remaining_slots(4, 6)
    0
    """
    if limit < 0 or checked_out < 0:
        raise ValueError("Expected non-negative counts")

    return min(0, limit - checked_out)
