"""AI stocks or Bitcoin one year out: one line, fully committed."""

import os
from pathlib import Path

CALL = (
    "AI stocks beat Bitcoin over the next year: earnings compound "
    "while scarcity just sits there hoping the next buyer feels "
    "poetic about it."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CALL + "\n", encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
