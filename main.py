# A late arrival blames a lock check, missed coffee, and yesterday’s meeting.
from pathlib import Path


def main():
    fragments = [
        "Maya, it’s 9:08 — ",
        "I checked the door lock seven times, ",
        "missed my coffee, ",
        "and was punctual for the wrong thing: yesterday’s meeting.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
