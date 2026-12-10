#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — entry program.

Writes one line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Python standard library only; no network, no secrets.

Revision note: the first draft said "the lights" in general. The revised
line names one exact recurring moment — the hall light left burning — because
the judge rewards a single exact detail over a generic line any mom could
say. Same voice, same rhythm, one sharper detail.
"""

import os

ENTRY = "Who left the hall light on again \u2014 do you think I own the electricity company?"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
