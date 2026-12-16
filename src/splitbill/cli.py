"""splitbill TOTAL PEOPLE [--tip PERCENT] [--json] [--names A,B,...] [--round-to STEP]: print what each person pays."""

import argparse
import json
import sys

from splitbill.core import round_up, split_bill, with_tip


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="splitbill", description=__doc__)
    parser.add_argument("total", type=float, help="the bill, e.g. 84.50")
    parser.add_argument("people", type=int)
    parser.add_argument("--tip", type=float, default=0.0, help="tip percent, e.g. 15")
    parser.add_argument("--json", action="store_true", help="print the shares as a JSON list of amounts")
    parser.add_argument("--names", help="comma-separated names, one per person, e.g. Ann,Bo,Cy")
    parser.add_argument(
        "--round-to", type=float, choices=[0.05, 0.1, 1.0], help="round each share up to the nearest 0.05, 0.10 or 1"
    )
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
    rounded = False
    if args.round_to is not None:
        step = round(args.round_to * 100)
        rounded_shares = [round_up(cents, step) for cents in shares]
        rounded = rounded_shares != shares
        shares = rounded_shares
    if args.json:
        print(json.dumps([cents / 100 for cents in shares]))
    else:
        for i, cents in enumerate(shares, 1):
            label = names[i - 1] if names else f"person {i}"
            print(f"{label}: {cents / 100:.2f}")
    if rounded:
        # With --json, stdout must stay a JSON list, so the note goes to stderr.
        note = f"shares rounded up to the nearest {args.round_to:.2f}"
        print(note, file=sys.stderr if args.json else sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
