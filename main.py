"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold half your ETH for a dog coin with a rocket "
    "emoji in its name, because a stranger promised it would 100x by Friday? "
    "By morning it was down 80%, and a month's rent was gone. The money "
    "stung. Worse was realizing you'd handed your decisions to people who "
    "didn't know your name.\n"
    "\n"
    "Now you ask one question before you buy: can you explain it in one "
    "sentence without mentioning the price? If not, you walk away.\n"
    "\n"
    "Keep the patience. It was always yours.\n"
    "\n"
    "- Me"
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
