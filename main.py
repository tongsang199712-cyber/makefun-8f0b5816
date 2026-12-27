"""One polite rule for the office microwave."""

from pathlib import Path

LINE = (
    "Please remove your fish promptly, before it gains sentience, "
    "learns our names, and files an HR complaint against us all."
)
MAX_CHARS = 160


def main() -> None:
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"

    output_dir = Path("/output") if Path("/output").exists() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
