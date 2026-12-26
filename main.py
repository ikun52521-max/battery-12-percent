#!/usr/bin/env python3
"""Write a one-line excuse from a phone clinging to 12 percent battery."""

import os

# The joke escalates from two tiny useful acts to one perfectly timed betrayal.
ENTRY = (
    "I'm at 12%: enough power to light up, check the time, "
    "and faint exactly when the directions matter."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140
    assert "\n" not in text
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
