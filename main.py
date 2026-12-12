#!/usr/bin/env python3
"""Emit one loading-screen tip about surviving everyday adult life."""

import os

TIP = (
    "Tip: Type HUMAN at the support chatbot three times; eventually "
    "it promotes you to a slower, equally confused human."
)


def validate(tip):
    if not tip.strip():
        raise ValueError("tip must not be blank")
    if not 1 <= len(tip) <= 160:
        raise ValueError("tip must be 1..160 characters")
    if len(tip.split()) > 25:
        raise ValueError("tip must be at most 25 words")
    if not tip.endswith("."):
        raise ValueError("tip should land as one finished sentence")


def main():
    validate(TIP)
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(TIP)
    os.chmod(destination, 0o644)
    print(TIP)
    print(f"{len(TIP)} chars, {len(TIP.split())} words")


if __name__ == "__main__":
    main()
