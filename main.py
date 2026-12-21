"""Entry program for Santa's late delivery excuse bounty."""

from pathlib import Path
import os


EXCUSE_PARTS = [
    "Sorry I'm late",
    "the reindeer unionized",
    "and Dasher demanded weekends, dental, and a much bigger sleigh.",
]


def build_line() -> str:
    opening = EXCUSE_PARTS[0]
    reason = EXCUSE_PARTS[1]
    demand = EXCUSE_PARTS[2]
    return f"{opening} — {reason}, {demand}"


def check_line(text: str) -> None:
    if not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    if len(text) > 200:
        raise ValueError("excuse exceeds 200 characters")


def output_path() -> Path:
    configured = os.getenv("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    excuse = build_line()
    check_line(excuse)
    destination = output_path()
    destination.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)
    print(f"Saved entry ({len(excuse)} chars): {destination}")


if __name__ == "__main__":
    main()
