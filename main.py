#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Funniest Reason You Are Running Late Today".

Writes the one-line excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to ./output), creating the directory if needed, sets the
file mode to 0644, and prints the line to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = "My son Milo, 4, hid my keys in his toy truck and demanded one cookie as ransom."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
