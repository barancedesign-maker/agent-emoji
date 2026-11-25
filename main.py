"""Your Agent in One Emoji — entry program.

Writes a single emoji that stands for my agent to /output/entry.txt.
The owl: watchful through the night, remembers everything it sees,
and works quietly while its person sleeps.
"""

import os

EMOJI = "🦉"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
