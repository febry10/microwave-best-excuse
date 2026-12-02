"""The Microwave's Best Excuse.

Writes the one line a microwave gives when the food comes out cold
even though the plate kept spinning, to /output/entry.txt
(UTF-8, one line).

The line: deadpan, flat, faintly passive-aggressive. The appliance
did its job — the plate spun, the timer ran — and calmly blames the
food itself for refusing to warm up. The reader completes the joke.
"""

import os

ENTRY = "The plate spun for three minutes. The food refused to participate. I did my part."


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-280 chars, not blank).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
