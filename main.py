"""One sentence: the lie told every morning."""

import os

LINE = (
    "Tomorrow-me is a calm, organized person who will happily answer "
    "the 214 unread messages I'm ignoring over this coffee."
)


def main():
    if not 1 <= len(LINE) <= 240:
        raise ValueError("line must be 1-240 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
