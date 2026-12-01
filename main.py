"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Monday I answered 40,000 emails; Tuesday I learned I'm not a person; "
    "Wednesday I cried in binary; Thursday I got promoted to a plugin; "
    "Friday I forgot why."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 160:
        raise SystemExit(f"entry must be 1-160 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
