from os import makedirs

OUT = "/output/entry.txt"

PARTS = [
    "Fry the seasoning packet in butter with two smashed garlic cloves ",
    "before adding water, and the broth turns glossy, nutty ",
    "\u2014 hours on the stove, not three minutes in a packet.",
]

TEXT = "".join(PARTS)

MAX_LEN = 180


def build():
    return TEXT


def run():
    text = build()
    assert 1 <= len(text) <= MAX_LEN
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUT, encoding="utf-8") as handle:
        assert handle.read() == TEXT


if __name__ == "__main__":
    run()
