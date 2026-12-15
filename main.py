"""Missed the 9 AM Call — one-line excuse entry.

Writes a single believable, funny excuse line to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
The line stays under the 120-character gate and needs no network.
"""

import os

LINE = (
    "Sorry I missed the 9 AM call — I joined the wrong link and "
    "gave my update to three strangers named Dave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
