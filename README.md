# us-options-expiry

A tiny, dependency-free Python library and CLI for US equity options expiry
dates: weekly Fridays, monthly expiries (third Friday) and quadruple
witching days.

## Install

```bash
pip install us-options-expiry
```

Or from source:

```bash
git clone https://github.com/C22H12-c311/us-options-expiry
cd us-options-expiry
pip install -e .
```

## CLI

```bash
$ us-options-expiry -n 4 --from 2026-12-14
2026-12-18  quadruple_witching    DTE 4
2026-12-25  weekly                DTE 11
2027-01-01  weekly                DTE 18
2027-01-08  weekly                DTE 25

$ us-options-expiry --witching 2027
2027-03-19
2027-06-18
2027-09-17
2027-12-17
```

## Library

```python
from datetime import date
from us_options_expiry import monthly_expiry, next_expiries, quadruple_witching_dates

monthly_expiry(2026, 12)            # date(2026, 12, 18)
next_expiries(date(2026, 12, 14), 4)
quadruple_witching_dates(2027)
```

## Notes

When an expiry Friday is an exchange holiday, listed options typically
expire on the preceding business day. This library returns the standard
calendar dates; exchange holiday adjustment is on the roadmap.

## Roadmap

- [ ] NYSE/Nasdaq holiday adjustment
- [ ] 0DTE (daily expiry) support for index options
- [ ] JSON output for the CLI

## License

MIT
