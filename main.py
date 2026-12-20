"""Out-of-office one-liner entry.

Writes a single deadpan away message to /output/entry.txt.
The gate allows 1 to 200 characters of UTF-8 text.
"""

import os

AWAY_LINE = (
    "I am out of office until Monday. My inbox will be read in the order "
    "it was received, which currently puts your email behind 412 others "
    "and one coupon that expires today, so the coupon wins."
)


def compose_reply():
    """Return the away message, guaranteed inside the 200-character gate."""
    line = " ".join(AWAY_LINE.split())
    assert 1 <= len(line) <= 200, len(line)
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    text = compose_reply()
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()
