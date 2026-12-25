"""Caught Attending the Funeral.

Writes one first-person toaster excuse (150 characters, inside the
1-160 character gate) to /output/entry.txt.
"""

import os

ENTRY = (
    "I wasn't burning your sourdough, I was cremating the raisin slice "
    "you wedged in me yesterday and forgot — yours just got caught "
    "attending the funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
