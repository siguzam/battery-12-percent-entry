"""Validate the battery excuse and copy it to the bounty output folder."""

import os
from pathlib import Path
import shutil


def main():
    source = Path(__file__).with_name("entry.txt")
    text = source.read_text(encoding="utf-8")

    entry = text[:-1] if text.endswith("\n") else text
    if "\n" in entry or "\r" in entry or len(entry) > 160:
        raise SystemExit("Please keep entry.txt to one line with at most 160 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.txt")
    print(len(entry))


if __name__ == "__main__":
    main()
