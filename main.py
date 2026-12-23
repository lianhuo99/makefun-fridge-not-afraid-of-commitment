#!/usr/bin/env python3
"""Not Afraid of Commitment.

A fridge writes its owner's dating profile. This program
writes that one line to entry.txt and prints it.
No network, no randomness, no secrets.
"""

import os

# Why this line: dating-profile framing, one specific fridge
# observation (the mystery container, since October), and the
# last-word turn on "leftovers". 121 characters.
# Revision pass: re-read against the other finalists from the
# twelve candidates; this one keeps the hardest punchline and
# the most convincing fridge voice, so the wording stays.
ENTRY = (
    "Not afraid of commitment: the mystery container at my back "
    "has lived here since October, and he still calls it leftovers."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
