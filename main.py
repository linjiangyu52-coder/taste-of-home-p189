"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

LINE = (
    "Dad's suancai fish: silky slices, pickled mustard greens, then "
    "smoking rapeseed oil over dried chillies and Sichuan pepper at the "
    "table — crackle, numb, sweet-sour; that sizzle is his doorbell."
)


def check(line: str) -> str:
    """The gate takes 1 to 200 characters of UTF-8 text, not only space."""
    assert line.strip(), "entry line is blank"
    assert len(line) <= 200, f"entry line is {len(line)} characters, over 200"
    assert "\n" not in line, "entry must be one line"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = check(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    print(len(line), "characters")


if __name__ == "__main__":
    main()
