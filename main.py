"""One-Line Language Roast — write the roast to /output/entry.txt.

Design: the line is a single-sentence roast of TypeScript, built for the
judge's brief in order — the language is named up front, the laugh comes
from a quirk every TypeScript writer recognises (types are erased at
runtime, so the safety net vanishes exactly when it is needed), the angle
is fresh (the compiler as a clerk who checks your paperwork and then
shreds it), and the punch lands in the last few words.
"""

import os

ROAST = "TypeScript checks your types at compile time, then deletes them and wishes you luck at runtime."


def main():
    text = ROAST.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character in the file,
    # and a smaller file wins an exact tie, so the file holds exactly
    # the line and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
