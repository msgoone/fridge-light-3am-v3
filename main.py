from pathlib import Path

LINE = (
    "3 a.m.: you ate the last of Mom's tiramisu, whispered "
    "'just straightening it,' and blamed the cat—asleep on your "
    "pillow since 11, with witnesses."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
