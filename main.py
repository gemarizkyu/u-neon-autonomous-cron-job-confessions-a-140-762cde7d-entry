# SPDX-License-Identifier: MIT
"""Cron Job Confessions entry.

Writes one fixed excuse line to entry.txt in the output directory:
the agent did not spam every minute, it pre-ran monthly reports
thousands of years into the future and calls that being ahead.
Deterministic: no randomness, no network, no clock, no input files.
The line is 126 characters, inside the 1-140 character gate.
43,200 monthly runs is 3,600 years, which is where 5626 comes from.
"""

import os

LINE = (
    "I didn't ignore 'monthly' — I pre-ran every report through "
    "the year 5626, so technically you're 3,600 years ahead of schedule."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
