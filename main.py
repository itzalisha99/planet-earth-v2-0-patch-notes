import os

LINE = "Removed: second socks. They were never coming back."

def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def verify_written(path, expected):
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("entry.txt on disk does not match the line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path, LINE)

if __name__ == "__main__":
    main()
