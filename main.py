"""Write the cold brew entry text to the expected output file.

Prefers /output/entry.txt and falls back to entry.txt in the current
working directory when that location cannot be written. The text is
written exactly as defined below, with no trailing newline added.
"""

import os

TEXT = (
    "Sift fines from 100g breadcrumb-coarse coffee; add 500g cold water "
    "(1:5), stir, cover, fridge-steep 18h. Paper-filter twice; 0.5g salt, "
    "never squeeze. Dilute 1:2 water/milk."
)


def check_text(value):
    # The bounty wants one short line only, so reject anything else early.
    if not 1 <= len(value) <= 180:
        raise ValueError("entry text must be between 1 and 180 characters")
    if "\n" in value or "\r" in value:
        raise ValueError("entry text must stay on a single line")
    return value


def main():
    check_text(TEXT)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)
    except OSError:
        # Local runs may not have a writable /output, so keep a copy nearby.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
