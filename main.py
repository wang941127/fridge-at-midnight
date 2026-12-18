import os

LINE = "At midnight I open the fridge and the leftover lasagna poses under its little spotlight, absolutely convinced my sleepy stare is the standing ovation it reheated itself for."
MAX_CHARS = 280


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "entry must be one sentence"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
