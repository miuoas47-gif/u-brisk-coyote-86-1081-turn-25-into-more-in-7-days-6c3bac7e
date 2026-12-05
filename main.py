#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes the one-line plan to answer.txt in the output directory named by
the MAKEFUN_OUTPUT_DIR environment variable (the grader sets it to /output;
locally it defaults to ./output). Deterministic by design: the plan is a
fixed string, there is no network access, no clock read and no randomness,
so every run writes byte-identical output and exits 0.
"""

import os
import sys

LINE = (
    "Buy a $25 window-cleaning kit (squeegee, bucket, soap), knock on doors "
    "offering $20 exterior window washes, do 2 houses a day for 6 days, and "
    "pocket about $215 profit - first house today, paid in cash on the spot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "answer.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
