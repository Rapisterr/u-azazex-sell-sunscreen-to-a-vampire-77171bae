"""Sell Sunscreen to a Vampire — one-line pitch.

Writes the pitch to /output/entry.txt, the gate file the sealed scorer
reads, and prints the same line to stdout.
"""

LINE = "Sunlight's the only thing that's ever killed you, and it comes in a $9 bottle now. Buy the sunscreen, keep the immortality."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
encoded = LINE.encode("utf-8")
assert 1 <= len(encoded) <= 199, f"line is {len(encoded)} bytes, gate needs 1-199"

with open("/output/entry.txt", "wb") as f:
    f.write(encoded)

print(LINE)
