#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — writes one lazy one-liner to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os

JOKE = "The remote slid off the couch, so I watched two hours of a channel I hate and called it fate."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
