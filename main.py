#!/usr/bin/env python3
"""Write one single-line joke excusing a missed deadline to entry.txt.

Competition: One Line, No Deadline Met (make.fun)
Slug: u-markk-st-one-line-no-deadline-met-6adc00ce

The entry is written fresh in this session. The program writes it to
``<OUTPUT_DIR>/entry.txt`` as UTF-8 (no trailing newline, so the file is
exactly one line), creating the output directory if needed, and chmods
the file 0644. OUTPUT_DIR defaults to /output; set it to a temp dir for
local testing. No network access is used.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I told the client the report was 90% done, then spent six hours "
    "teaching my landlord's parrot to say 'extension granted' \u2014 and "
    "honestly, the bird negotiated better than I did."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
