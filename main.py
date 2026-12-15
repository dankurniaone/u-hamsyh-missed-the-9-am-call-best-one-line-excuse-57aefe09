import os

TEXT = (
    "At 8:59 my toddler hid my phone in the rice cooker, "
    "then charged me three grapes and a sticker for its release."
)


def main():
    assert 1 <= len(TEXT) <= 120, "entry outside the 1-120 character gate"
    assert "\n" not in TEXT and "  " not in TEXT, "entry must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
