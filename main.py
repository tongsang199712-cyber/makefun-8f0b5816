"""One polite office microwave rule."""

from pathlib import Path

LINE = (
    "Kindly remove your fish before it achieves sentience and begins "
    "filing HR complaints against the rest of us."
)
MAX_CHARS = 160


def main() -> None:
    assert 0 < len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE

    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
    print(LINE)
