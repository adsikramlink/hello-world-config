#!/usr/bin/env python3
"""Funniest excuse for a 400-line config that prints hello world."""

import os

ENTRY = (
    "Hello world deserved a staging environment, feature flags, and a "
    "rollback plan — what if 'hello' had to become 'hi' mid-incident?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
