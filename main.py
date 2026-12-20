"""Entry for make.fun competition u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.

Writes one out-of-office auto-reply line (plus one trailing LF) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Python 3 standard library
only, no network, deterministic: the same bytes every run.
"""

import os

LINE = (
    "Out of office until Tuesday: I scheduled 30 cheerful emails to land at "
    "8:59 while I'm away, so the team thinks I never left, and I can't cancel "
    "the one announcing my promotion."
)

# The gate wants UTF-8 text of 1 to 200 characters, not only white space;
# one physical line plus exactly one LF stays inside the 150-196 target.
TRAILING_LF = "\n"


def main():
    assert all(ord(ch) < 128 for ch in LINE), "entry line must stay ASCII"
    assert 0 < len(LINE) + len(TRAILING_LF) <= 200, "entry must pass the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + TRAILING_LF)


if __name__ == "__main__":
    main()
