"""Write one short bathroom-mirror note for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "Your dad's reading glasses are on the soap dish again. "
    "He is in the kitchen right now, looking for them with great confidence."
)


def output_folder() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
