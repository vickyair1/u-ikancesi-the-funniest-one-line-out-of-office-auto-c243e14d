"""Entry for The Funniest One-Line Out-of-Office Auto-Reply on make.fun.

Writes the single auto-reply line to /output/entry.txt.
"""

import os

LINE = (
    "Out of office until Monday. I have no access to email, which is a lie "
    "I rehearsed in the mirror and will defend under oath."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
