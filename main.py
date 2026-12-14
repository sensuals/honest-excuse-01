"""Write the locked honest excuse to /output/entry.txt.

One line to a boss about a missed deadline: honest, small, and
specific enough to be true. The same bytes on every run.
"""

import os

ENTRY = (
    "I sent the finished report to Daniel in Sales at 4:58. "
    "He has read it, praised it, and forwarded it to his boss. "
    "Only the address was late."
)


def main() -> None:
    # Deterministic output: no network, no input, no clock.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
