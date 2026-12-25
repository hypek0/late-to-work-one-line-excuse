# A delayed lift and lost breakfast turn into a neighbourly reassurance.
# A neighbourly lift hold and a sacrificed breakfast earn a warm reversal.
from pathlib import Path


def main():
    fragments = [
        "Rosa, it’s 9:12 — ",
        "I held the lift for my neighbour and his one slow goodbye; ",
        "lost my toast, ",
        "but he says I’m late because he’s too nice.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
