import os

ENTRY = "SPF 100: this vampire walks his daughter down the aisle at her noon wedding — and stays for the photos instead of smoldering in the front pew."


def main() -> None:
    # Gate: one line, 1-199 UTF-8 characters, not only whitespace.
    # The pitch: sunscreen as a noon-wedding pass — the vampire stays for the photos.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
