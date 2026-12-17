# Last Cookie Excuse
import os
from pathlib import Path

TEXT = "I had to eat the last gingerbread man. He saw me eat his family."

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))
