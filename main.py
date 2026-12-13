"""Write the one-line telur balado entry to its output file."""

from pathlib import Path

ENTRY = (
    "Mum's telur balado: fry boiled eggs till their skins blister and "
    "crackle, then roll them in glossy red chilli paste — Dad counts "
    "all eight before dinner, so none can vanish quietly."
)


def deliver() -> None:
    payload = ENTRY + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    deliver()
