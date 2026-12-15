import os

TEXT = "I joined a different team's 9:00 standup, got assigned two tickets, and finished one before noticing."


def main():
    assert 1 <= len(TEXT) <= 120
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
