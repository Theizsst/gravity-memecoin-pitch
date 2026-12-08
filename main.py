"""One-Line Memecoin Pitch — entry program.

Writes one sentence to /output/entry.txt: an invented memecoin name
with its pitch. Gate: UTF-8 text, 1 to 160 characters.
"""

import os

LINE = (
    "GRAVITY ($GRV): the first memecoin that only ever goes down, "
    "guaranteed, so for once every holder knows exactly what "
    "tomorrow holds."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
