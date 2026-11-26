import os
from pathlib import Path

LINE = "Today in Mondayville: overcast with a 100% chance of Monday, highs of 9 a.m., lows of Friday."
# 93 characters, within the 120-character gate.

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
