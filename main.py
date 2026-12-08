"""Houseplant's One-Line Review of You — make.fun bounty entry.

Writes the one-line review (the houseplant's own quarterly performance
review of its owner) to /output/entry.txt and prints it.

The joke structure: the plant acts like an HR reviewer filing a quarterly
performance review — it keeps a ledger of the owner's specific crimes
(47 days without water, 3 surprise relocations, 1 search for
"is my fern dead yet"), then lands the twist in the last beat: the plant
survived the desert, but it may not survive the owner. First-person
plant voice, concrete numbers, three beats, dark final reversal.
"""

ENTRY = "Quarterly review: 47 days without water, 3 surprise relocations, 1 search for 'is my fern dead yet' — verdict: I survived the desert, but I may not survive you."


def main() -> None:
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"ENTRY must be 1-199 characters, got {len(ENTRY)}")
    ENTRY.encode("utf-8")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be exactly ENTRY.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt does not match ENTRY")
    if "\n" in written or "\r" in written:
        raise ValueError("read-back is not a single line")
    if not 1 <= len(written) <= 199:
        raise ValueError(f"read-back must be 1-199 characters, got {len(written)}")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
