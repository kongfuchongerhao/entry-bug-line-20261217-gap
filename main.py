"""Self-Incriminating Bug Lines: one-line entry."""

import os
from pathlib import Path

ENTRY = (
    "Bug: app forgot my new password right after I changed it and "
    "told absolutely no one, including me."
)


assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
