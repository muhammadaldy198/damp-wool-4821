"""Write the alarm clock's one-sentence excuse to the output file."""

import os

SENTENCE = (
    "For 214 nights you hung wet socks on my bells to dry, "
    "so at 6:40 I put them on your hands and left you late applauding in damp wool."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
