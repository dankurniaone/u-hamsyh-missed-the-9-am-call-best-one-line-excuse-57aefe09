import os

TEXT = (
    "At 8:59 the fire drill made me floor captain; I evacuated 14 people, "
    "then realized the call was upstairs."
)


def main():
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
