import os

TEXT = "At 8:56 a film crew closed my street, handed me a script page, and kept me as an extra until the 9:04 take ended."


def main():
    assert 1 <= len(TEXT) <= 120
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
