from datetime import date

import pytest

from us_options_expiry import (
    is_monthly_expiry,
    is_quadruple_witching,
    monthly_expiry,
    next_expiries,
    quadruple_witching_dates,
)


def test_monthly_expiry_third_friday():
    assert monthly_expiry(2026, 12) == date(2026, 12, 18)
    assert monthly_expiry(2027, 1) == date(2027, 1, 15)


def test_is_monthly_and_witching():
    assert is_monthly_expiry(date(2026, 12, 18))
    assert is_quadruple_witching(date(2026, 12, 18))
    assert not is_quadruple_witching(date(2027, 1, 15))
    assert not is_monthly_expiry(date(2026, 12, 25))


def test_quadruple_witching_dates():
    dates = quadruple_witching_dates(2026)
    assert len(dates) == 4
    assert all(d.weekday() == 4 for d in dates)
    assert dates[-1] == date(2026, 12, 18)


def test_next_expiries_from_friday_inclusive():
    expiries = next_expiries(date(2026, 12, 18), 3)
    assert [e.day for e in expiries] == [
        date(2026, 12, 18),
        date(2026, 12, 25),
        date(2027, 1, 1),
    ]
    assert expiries[0].kind == "quadruple_witching"
    assert expiries[0].dte(date(2026, 12, 18)) == 0


def test_next_expiries_negative_count():
    with pytest.raises(ValueError):
        next_expiries(date(2026, 12, 18), -1)
