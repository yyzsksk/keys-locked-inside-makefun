from pathlib import Path

ENTRY = (
    "Sorry, but you patted your pockets, said 'phone, wallet' twice, "
    "and never mentioned us, so we took the hint and stayed on the hook "
    "to see when 'keys' got invited."
)


BEATS = ("phone, wallet", "took the hint", "got invited")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert all(beat in ENTRY for beat in BEATS)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
