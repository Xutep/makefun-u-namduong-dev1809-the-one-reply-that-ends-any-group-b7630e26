#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument."""

import os

# Mock-official ruling plus a consequence nobody wants: the next
# person to keep arguing volunteers to host Christmas. Twenty words.
REPLY = (
    "Official ruling: you're all right, nobody's reading the thread "
    "anyway, and whoever replies next volunteers to host Christmas. "
    "Court adjourned."
)


def validate(reply: str) -> str:
    """Enforce the gate: 1-280 UTF-8 characters, at most 25 words."""
    if not 1 <= len(reply) <= 280:
        raise ValueError("reply must be 1 to 280 characters")
    if len(reply.split()) > 25:
        raise ValueError("reply must be 25 words or fewer")
    if not reply.strip():
        raise ValueError("reply must not be only white space")
    return reply


def main() -> None:
    validate(REPLY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REPLY + "\n")


if __name__ == "__main__":
    main()
