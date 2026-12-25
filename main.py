import os
import sys
from pathlib import Path

TEXT = "You set me to five because four was taking too long. Four was plenty. Now the toast is black and you are looking at me."

def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")

def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)

if __name__ == "__main__":
    main()
