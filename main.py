"""Write the one-line entry to entry.txt.

The line is fixed, so every run writes identical bytes.
Brief: Funniest one-line excuse for forgetting a birthday, max 200 characters, exactly one line.
"""

import os

ENTRY_TEXT = "I didn't forget your birthday — I remembered it so hard on Tuesday that I celebrated alone, panicked, and ate your cake as evidence."
CAP = 200


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT
    assert "\n" not in saved
    assert len(saved) <= CAP, len(saved)
    print(f"entry delivered: {len(saved)} characters (cap {CAP})")


if __name__ == "__main__":
    main()
