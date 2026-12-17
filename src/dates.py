from datetime import date


def days_between(start: date, end: date) -> int:
    """Return the number of days between two dates.

    The result is the difference ``end - start`` expressed in days. If ``end`` is
    after ``start`` the result is positive; if they are the same day the result is
    ``0``; if ``end`` is before ``start`` the result is negative.
    """
    return (end - start).days
