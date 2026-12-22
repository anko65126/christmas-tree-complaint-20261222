"""Write the Christmas tree complaint entry to /output/entry.txt."""

import os

COMPLAINT = (
    "I stood in your corner for 24 days holding 63 ornaments and one "
    "angel with vertigo, and this morning the cat got a stocking, the "
    "dog got a stocking, and I got watered once, with ice in it."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as target:
        target.write(COMPLAINT)


if __name__ == "__main__":
    write_entry()
