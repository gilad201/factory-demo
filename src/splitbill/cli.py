"""splitbill TOTAL PEOPLE [--tip PERCENT] [--json]: print what each person pays."""

import argparse
import json

from splitbill.core import split_bill, with_tip


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="splitbill", description=__doc__)
    parser.add_argument("total", type=float, help="the bill, e.g. 84.50")
    parser.add_argument("people", type=int)
    parser.add_argument("--tip", type=float, default=0.0, help="tip percent, e.g. 15")
    parser.add_argument("--json", action="store_true", help="print the shares as a JSON list of amounts")
    args = parser.parse_args(argv)
    total = with_tip(round(args.total * 100), args.tip)
    shares = split_bill(total, args.people)
    if args.json:
        print(json.dumps([cents / 100 for cents in shares]))
    else:
        for i, cents in enumerate(shares, 1):
            print(f"person {i}: {cents / 100:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
