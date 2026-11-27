"""Write one line of earned pride to /output/entry.txt."""

import os

LINE = "After six months of dawn practice, Ibu Sari steadies her hands, writes her own name on the market stall sign, and steps back to read it aloud, slowly, without help."


def main():
    # Keep the sealed gate's bounds explicit: 1-240 chars, not only whitespace.
    assert 1 <= len(LINE) <= 240 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
