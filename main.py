"""The Router's Alibi — make.fun entry.

Writes one comedic line, spoken by a WiFi router, to /output/entry.txt.
The line must be 1-140 characters of UTF-8 text.
"""

import os

ENTRY = (
    "Final boss, 1 HP — and I handed your WiFi to the fridge. "
    "It was mid-update, and unlike me, it actually has ice."
)
# The router's alibi: a jealous, self-deprecating router hands the WiFi
# to the fridge at the worst moment (final boss, 1 HP) — because the
# fridge, unlike the router, actually has ice. One named moment, one
# named rival, one turn, ends on the image. 111 characters.


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
