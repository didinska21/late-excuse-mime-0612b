"""Write the one-line late excuse entry to /output/entry.txt.

Standard library only; the entry is a single line under the 160-character cap.
"""

import os

ENTRY = (
    "I got stuck in an elevator with a mime, and by the time we got out "
    "he'd taught me to be trapped more convincingly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
