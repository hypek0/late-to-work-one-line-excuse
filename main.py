# Write a short humorous excuse to the required output file.
from pathlib import Path


def main():
    fragments = [
        "Sorry, boss — ",
        "my 7:42 bus drove past my stop, ",
        "so I chased it two streets ",
        "and arrived as my own cardio excuse.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
