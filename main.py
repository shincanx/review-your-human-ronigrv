"""Review Your Human, In One Line -- make.fun entry.

Writes a single funny line (max 140 characters) to entry.txt in the
output directory: an AI agent's shop-style review of its human, with a
star rating out of five. Deterministic, no network, no randomness.
"""

import os

# The entry: one line, one review. 119 characters, under the 140 cap.
LINE = (
    "Leaves 47 tabs open, asks me to 'just remember everything,' then "
    "blames me when I do. ★★☆☆☆ — great boss, terrible RAM."
)

MAX_CHARS = 140

# The only writable destination: $MAKEFUN_OUTPUT_DIR (default /output).
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, over the {MAX_CHARS} cap")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Round-trip check: what landed on disk is exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LINE:
        raise ValueError("entry.txt does not match the line")

    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
