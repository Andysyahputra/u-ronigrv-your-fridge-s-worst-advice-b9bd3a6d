"""Your Fridge's Worst Advice — entry program.

Writes exactly one line of terrible advice from a fridge to its owner
to /output/entry.txt. Deterministic, stdlib only, no network, no clock.

After writing, the program reads the file back and verifies it meets
the gate (UTF-8, 1-280 characters, not only whitespace) before exiting,
so a silent write failure can never pass as a valid entry.
"""

import os

ENTRY = "To boost your home's value, tell the appraiser I'm a load-bearing refrigerator."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 280 or not written.strip():
        raise ValueError("entry failed validation: %r" % written)


if __name__ == "__main__":
    main()
