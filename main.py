"""Deliver Santa's late-delivery excuse as a single line."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_LEN = 140


def excuse():
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not line:
        raise ValueError("Santa has no excuse ready")
    if len(line) > MAX_LEN:
        raise ValueError(f"excuse is {len(line)} chars; limit {MAX_LEN}")
    if "\n" in line:
        raise ValueError("the excuse must fit on one line")
    return line


def save(line):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    if path.read_text(encoding="utf-8").strip() != line:
        raise RuntimeError("delivered excuse differs from the source")
    return path


if __name__ == "__main__":
    text = excuse()
    print(save(text), len(text))
