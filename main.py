"""Write the one-line smart-fridge group-chat message to the output file.

Deterministic, stdlib only, no network or input. The line is the message
the fridge sends the family group chat after the fourth 2 AM door opening.
"""

import os

LINE = (
    "Fourth visit since 2 AM, Kevin: the lasagna still hasn't texted back, "
    "so I told the family chat you're dating it."
)


def main():
    assert 100 <= len(LINE) <= 125, len(LINE)
    assert LINE.count(".") == 1 and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as fh:
        assert fh.read().strip() == LINE
    print(LINE)


if __name__ == "__main__":
    main()
