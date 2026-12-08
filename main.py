"""Write one compact, repeatable AI Shorts formula to /output/entry.txt.

The formula locks three repeatable parts: a 0-2s hook template, a
word-by-word caption system, and timestamped retention beats ending
in a loop back to the opening alarm.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm+wallet moved, caption 'It earned while I slept'; "
    "CAPTIONS word-by-word, highlight numbers; "
    "BEATS 02:00/03:30/05:00 actions, one failure, final balance + tomorrow's question; "
    "end loops to alarm. Same locks daily."
)


def main() -> None:
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no surrounding whitespace"
    assert len(ENTRY + "\n") <= 280, "ENTRY plus newline must be at most 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
