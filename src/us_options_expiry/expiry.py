"""Calculate US equity options expiry dates.

Standard US listed equity options expire on Fridays. Monthly options expire
on the third Friday of each month; quadruple witching falls on the third
Friday of March, June, September and December.

Note: when an expiry Friday is an exchange holiday, expiry typically moves
to the preceding business day. Holiday calendars are intentionally out of
scope for this version; dates returned here are the standard calendar dates.
"""

from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta

FRIDAY = 4  # date.weekday(): Monday=0 ... Friday=4
WITCHING_MONTHS = (3, 6, 9, 12)


@dataclass(frozen=True)
class Expiry:
    """A single expiry date with its classification."""

    day: date
    kind: str  # "weekly", "monthly" or "quadruple_witching"

    def dte(self, today: date | None = None) -> int:
        """Days to expiry from ``today`` (defaults to the current date)."""
        return (self.day - (today or date.today())).days


def monthly_expiry(year: int, month: int) -> date:
    """Return the third Friday of ``year``-``month``."""
    first = date(year, month, 1)
    offset = (FRIDAY - first.weekday()) % 7
    first_friday = first + timedelta(days=offset)
    return first_friday + timedelta(weeks=2)


def is_monthly_expiry(day: date) -> bool:
    return day == monthly_expiry(day.year, day.month)


def is_quadruple_witching(day: date) -> bool:
    return day.month in WITCHING_MONTHS and is_monthly_expiry(day)


def _classify(day: date) -> str:
    if is_quadruple_witching(day):
        return "quadruple_witching"
    if is_monthly_expiry(day):
        return "monthly"
    return "weekly"


def _next_friday(day: date, *, inclusive: bool) -> date:
    offset = (FRIDAY - day.weekday()) % 7
    if offset == 0 and not inclusive:
        offset = 7
    return day + timedelta(days=offset)


def weekly_expiries(start: date, count: int) -> list[Expiry]:
    """Return the next ``count`` Friday expiries on or after ``start``."""
    if count < 0:
        raise ValueError("count must be >= 0")
    first = _next_friday(start, inclusive=True)
    return [
        Expiry(day=first + timedelta(weeks=i), kind=_classify(first + timedelta(weeks=i)))
        for i in range(count)
    ]


def next_expiries(start: date | None = None, count: int = 8) -> list[Expiry]:
    """Return the next ``count`` expiries on or after ``start`` (today)."""
    return weekly_expiries(start or date.today(), count)


def quadruple_witching_dates(year: int) -> list[date]:
    """Return the four quadruple witching dates of ``year``."""
    return [monthly_expiry(year, month) for month in WITCHING_MONTHS]


def month_calendar(year: int, month: int) -> str:
    """Plain-text calendar with the monthly expiry marked by ``*``."""
    expiry = monthly_expiry(year, month)
    lines = calendar.month(year, month).rstrip("\n").split("\n")
    marked = []
    for line in lines:
        if str(expiry.day) in line.split():
            line = line.replace(f"{expiry.day:2d}", f"{expiry.day:2d}*", 1)
        marked.append(line)
    return "\n".join(marked)
