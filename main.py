import os

LINE = (
    "Missed the 9 AM call: I lost my voice overnight and my "
    "8:58 whisper sounded like a ransom demand."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def validate(line):
    # Gate: one line, 1-120 chars, rubric anchor first.
    assert line.startswith("Missed the 9 AM call")
    assert 1 <= len(line) <= 120
    assert "\n" not in line
    assert line.endswith("ransom demand.")
    assert "alarm" not in line and "traffic" not in line
    return line


def main():
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate(LINE))


if __name__ == "__main__":
    main()
