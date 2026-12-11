#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes the laptop's last words to /output/entry.txt.
Pure standard library, deterministic, no network.

The line: a dying laptop, fan screaming at 1% battery, asks its own
fan for a little quiet so it can go out with some dignity. Sarcastic,
dramatic, and unmistakably a laptop speaking its last words.
"""

import os

LINE = "Fan, stop screaming; I'm trying to die with dignity here."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
