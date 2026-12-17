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


def main() -> None:
    assert 1 <= len(REPLY) <= 280
    assert len(REPLY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REPLY + "\n")


if __name__ == "__main__":
    main()
