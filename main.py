"""Late Again: The One-Line Excuse Contest entry.

Writes a single funny excuse for being late (160 characters at most)
to /output/entry.txt and prints it. Free, offline, deterministic.
"""

import os

MAX_CHARS = 160

ENTRY = (
    "Sorry I'm late, my GPS kept saying 'recalculating' so confidently "
    "I assumed it had found me a better life and took the scenic route there."
)


def main() -> None:
    """Validate the entry, write it to /output/entry.txt, and print it."""
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    )
    assert "\n" not in ENTRY, "entry must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
