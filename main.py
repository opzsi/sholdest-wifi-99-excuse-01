"""One last second of power."""

import os
from pathlib import Path

ENTRY = "I stopped at 99% because even I need one last second of power over you, and your download was starting to feel entitled."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
