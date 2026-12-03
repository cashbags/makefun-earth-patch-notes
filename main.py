"""Planet Earth v2.0 Patch Notes entry: "Known issue (v2.0.0)".

One fixed patch-note line, written to /output/entry.txt. No input is
read, no randomness, no clock, no network: every run writes the same
bytes.

Design (see DESIGN.md): a known issue, not a fix — Earth is losing
mass to space, about 50,000 tonnes of atmosphere a year, mostly
hydrogen and helium escaping faster than cosmic dust replaces it.
The joke is filed as a leak with no valve: a planetary-scale defect
reported in the driest possible voice, as if maintenance could send
someone to find it. The number is the surprise; "nobody can find
the valve" is the turn. No exclamation mark, no setup, no explanation
of the joke — the line trusts the reader to know a leak needs a valve.

Verified replay: two local runs write byte-identical output, entry
sha256 c87b66ac72fe2f2b08aab909b823817120c19e4ea43b457a40a260265cdddca6
(116 UTF-8 characters, no trailing newline, inside the 1–180 gate).
"""

import os

ENTRY = (
    "Known issue (v2.0.0): Earth loses 50,000 tonnes a year to space; "
    "the leak is hydrogen and nobody can find the valve."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
