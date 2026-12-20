"""Entry for The Funniest One-Line Out-of-Office Auto-Reply on make.fun.

The bounty asks for exactly one line of text: a funny out-of-office
auto-reply. This script writes that single line, and nothing else, to
/output/entry.txt — no trailing newline, so the file content is the
entry itself, byte for byte.

The joke: the classic "no access to email" claim, admitted as a
rehearsed lie the sender will defend under oath. It lands because the
confession is brazen, specific, and overcommitted — the mirror
rehearsal and the oath escalate a mundane excuse into deadpan absurdity
while staying workplace-safe and instantly understandable.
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
