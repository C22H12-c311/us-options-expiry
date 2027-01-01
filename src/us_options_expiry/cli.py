"""Command line interface: ``us-options-expiry``."""

from __future__ import annotations

import argparse
from datetime import date

from .expiry import next_expiries, quadruple_witching_dates


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="us-options-expiry",
        description="List upcoming US options expiry dates.",
    )
    parser.add_argument("-n", "--count", type=int, default=8,
                        help="number of expiries to show (default 8)")
    parser.add_argument("--from", dest="start", metavar="YYYY-MM-DD",
                        help="start date (default today)")
    parser.add_argument("--witching", type=int, metavar="YEAR",
                        help="print quadruple witching dates for YEAR and exit")
    args = parser.parse_args(argv)

    if args.witching:
        for day in quadruple_witching_dates(args.witching):
            print(day.isoformat())
        return 0

    start = date.fromisoformat(args.start) if args.start else date.today()
    for expiry in next_expiries(start, args.count):
        print(f"{expiry.day.isoformat()}  {expiry.kind:<20}  DTE {expiry.dte(start)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
