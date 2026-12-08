#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun bounty entry.

Writes the entry sentence to /output/entry.txt and prints it to stdout.
Python 3.13, standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "Fry sliced garlic in chili oil until golden, then pour the steaming "
    "broth over noodles cooked just shy of done and crown with a jammy "
    "six-minute egg and scallions."
)


def main() -> None:
    # Bounty cap is 180 characters, excluding the trailing newline.
    assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, over the 180 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
