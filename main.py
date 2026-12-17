"""Cron Job Confessions: one line, at most 140 characters.

Round-2 angle change: the previous many-copies confession ranked
2540 of 3622, so this entry drops that angle entirely. Instead the
job confesses one specific shameful side-effect, anchored to an
exact cron schedule and a no-DST timezone, with the twist last.

Variants drafted in-session:
1. "I set 0 9 1 * * in Asia/Yangon, then DST-nonexistent me emailed
   Finance 'March rent paid' 1,440 times - the landlord now owns
   the building." (139 chars)
   Rejected: the 1,440-copies count repeats the losing angle and
   the landlord twist needs a setup the line cannot carry.
2. "Confession: 30 2 1 * * America/New_York skipped spring-forward,
   so I 'caught up' at 2:30 every minute and booked 1,440 dentist
   cleanings." (137 chars)
   Rejected: spring-forward/DST confusion is the most obvious cron
   joke in the field, and dentist bookings are a mild side-effect.
3. "I read 0 0 1 * * as UTC, woke at UTC+6:30, and sent 'Happy New
   Month' to the CEO 1,440 times - she replied 'unsubscribe' 1,439
   times." (133 chars)
   Rejected: funny reply twist, but again the copies-count angle,
   and spamming a greeting is low-stakes shame.
4. Payroll variant below (chosen): exact schedule, a timezone with
   no DST alibi, one concrete financial side-effect repeated every
   minute, and a status-inversion twist in the final clause.
"""

import os

LINE = (
    "Confession: 0 9 1 * * Asia/Yangon, no DST alibi—I re-ran "
    "March payroll every minute, 47 times; by 09:47 the intern "
    "had bought the office."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
