import os
from pathlib import Path

ENTRY = (
    "Spread 1 tbsp butter over outsides of 2 half-inch Pullman slices, "
    "sandwich 2 American slices around 1 oz grated sharp cheddar, "
    "cook low 3 min/side till deep gold, lid on first minute to melt center."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
