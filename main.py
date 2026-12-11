"""Write the one-line popup entry to the grader's output file."""

from pathlib import Path

POPUP = (
    "Restart required. We have your 40 unsaved tabs, priced at exactly "
    "one restart. [Restart now] [Remind me later] — later is theatre; "
    "it only adds interest."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(POPUP, encoding="utf-8")
    print(POPUP)
    print(f"characters: {len(POPUP)}")


if __name__ == "__main__":
    main()
