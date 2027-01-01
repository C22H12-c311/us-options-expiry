"""US options expiry date utilities."""

from .expiry import (
    Expiry,
    is_monthly_expiry,
    is_quadruple_witching,
    monthly_expiry,
    next_expiries,
    quadruple_witching_dates,
    weekly_expiries,
)

__all__ = [
    "Expiry",
    "is_monthly_expiry",
    "is_quadruple_witching",
    "monthly_expiry",
    "next_expiries",
    "quadruple_witching_dates",
    "weekly_expiries",
]

__version__ = "0.1.0"
