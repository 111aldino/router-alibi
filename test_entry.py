"""Local check for the entry file written by main.py."""

import os

PATHS = ["/output/entry.txt", "./output/entry.txt"]


def main():
    text = None
    for p in PATHS:
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                text = f.read()
            break
    assert text is not None, "entry.txt not found"
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    print(f"PASS {len(text)} chars: {text}")


if __name__ == "__main__":
    main()
