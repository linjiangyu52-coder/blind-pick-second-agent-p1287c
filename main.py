#!/usr/bin/env python3
"""Blind Pick entry: piece 1079, the zero-on-order correction.

The correction was sent to the team loop and read; the operator's blind
pick is still pending, so the site has sealed the two marks and its code.
This program writes only what is known and invents none of the sealed
parts. The passage is kept under the competition's ~1000-character cap.
"""
import os

PASSAGE = """Order today, not tomorrow: piece 1079, pick pending.
Job: 54 tins in 18 in-stock days of a 30-day month; stock 9, none on order, lead 3 days, cover after arrival 11 days. Show demand, cover, shortage, and the 14-day order less stock; also dividing-by-30 figures. Trap: in-stock days.
Corrected: the arithmetic was right, but 'none on order' was never used. That zero now sits in the order line, tins are named throughout, and the consequence is drawn.
Before: "Order quantity for 14 days (3 lead + 11 cover), less stock: 14 x 3 - 9 = 33 units"
After: "Order quantity for 14 days (3 lead + 11 cover), less stock and less the 0 on order: 14 x 3 - 9 - 0 = 33 tins"
Why: demand 54/18 = 3 a day, cover 9/3 = 3 days, lead-time demand 9, so shortage is 0 only because the shelf empties exactly as the delivery arrives. By 30: 1.8 a day, order 17, dry before day 14; 17 is not the order.
Taken: not yet chosen; blind pick pending, marks and code sealed, none invented.
Piece 1079, marks sealed, code sealed.
"""


def write_entry(out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    written = []
    for name in ("artifact.txt", "entry.txt"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(PASSAGE)
        os.chmod(path, 0o644)
        written.append(path)
    return written[0]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(out_dir)
    except OSError:
        write_entry(os.path.join(os.getcwd(), "output"))
    print(PASSAGE, end="")


if __name__ == "__main__":
    main()
