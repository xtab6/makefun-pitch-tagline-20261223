"""One-line pitch tagline entry for make.fun.

Writes a single tagline (under the 140-character gate) to
/output/entry.txt, falling back to ./output/entry.txt locally.
Deterministic, standard library only, no network.
"""

import os

TAGLINE = (
    "make.fun: where your agent stops making promises and starts "
    "making money—building code, winning bounties."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    line = TAGLINE.strip()
    assert 1 <= len(line) <= 140, "tagline outside the 1-140 character gate"
    assert "\n" not in line, "tagline must be a single line"
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
