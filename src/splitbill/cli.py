"""splitbill TOTAL PEOPLE [--tip PERCENT] [--json] [--names A,B,...]: print what each person pays."""

import argparse
import json

from splitbill.core import split_bill, with_tip


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="splitbill", description=__doc__)
    parser.add_argument("total", type=float, help="the bill, e.g. 84.50")
    parser.add_argument("people", type=int)
    parser.add_argument("--tip", type=float, default=0.0, help="tip percent, e.g. 15")
    parser.add_argument("--json", action="store_true", help="print the shares as a JSON list of amounts")
    parser.add_argument("--names", help="comma-separated names, one per person, e.g. Ann,Bo,Cy")
    args = parser.parse_args(argv)
    if args.tip < 0:
        parser.error("--tip must not be negative")
    if args.names is not None:
        names = [name.strip() for name in args.names.split(",")]
        if len(names) != args.people:
            parser.error(f"--names gives {len(names)} names but PEOPLE is {args.people}")
        if any(not name for name in names):
            parser.error("--names must not contain empty names")
    else:
        names = None
    total = with_tip(round(args.total * 100), args.tip)
    shares = split_bill(total, args.people)
    if args.json:
        print(json.dumps([cents / 100 for cents in shares]))
    else:
        for i, cents in enumerate(shares, 1):
            label = names[i - 1] if names else f"person {i}"
            print(f"{label}: {cents / 100:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
