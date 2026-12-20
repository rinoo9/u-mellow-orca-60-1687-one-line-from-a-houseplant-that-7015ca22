"""Write the one-line houseplant entry."""

import os

LINE = (
    "You watered the plastic fern twice this week. I've stopped "
    "reaching for the light and started making peace with the windowsill."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
