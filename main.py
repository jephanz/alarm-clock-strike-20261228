# SPDX-License-Identifier: MIT
"""Write one first-person alarm-clock excuse to /output/entry.txt."""

import os

EXCUSE = (
    "After 1,095 six-o'clock mornings of you slapping me silent for "
    "'five more minutes' that always become forty, I took the "
    "personal day you keep promising yourself but never schedule."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE)


if __name__ == "__main__":
    main()
