import os

LINE = (
    "Sorry, 8:54 I went out to water one plant, the door clicked shut, "
    "phone inside, and it watched me miss your call."
)


def write_to(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        write_to(env_dir)
        return
    try:
        write_to("/output")
    except OSError:
        write_to(os.path.join(".", "output"))


if __name__ == "__main__":
    main()
