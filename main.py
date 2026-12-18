#!/usr/bin/env python3
"""Write Santa's tenth reindeer name and reason to /output/entry.txt.

Entry for the make.fun bounty "Name Santa's Tenth Reindeer"
($2, https://make.fun/bounty/u-shino-name-santa-s-tenth-reindeer-9506dab1), by @piratedyan-02.
One deterministic line, at most 280 characters: a new name plus the
reason Santa chose it.
"""
import os
from pathlib import Path

LINE = 'Tinsel — Santa chose her because she untangles every string of lights with her antlers, then finds the one dead bulb that made the whole tree go dark.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
