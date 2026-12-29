"""Everyone can enter your home except you.

The original key's one-sentence excuse, written to entry.txt
in MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

COPY_HOLDERS = [
    "Your ex can get in",
    "your cleaner can get in",
    "Chad the dog walker can get in",
]
LOCK_IN = "so at 9:40 the original key locked itself inside"
TWIST = "because everyone can enter your home except you."


def entry_line():
    holders = ", ".join(COPY_HOLDERS)
    return f"{holders}, {LOCK_IN}, {TWIST}"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_line() + "\n")
    return path


def check_entry(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    lines = text.strip().splitlines()
    assert len(lines) == 1, lines
    assert 1 <= len(lines[0]) <= 200, len(lines[0])
    assert lines[0].count(".") == 1, lines[0]
    return lines[0]


def main():
    line = check_entry(write_entry(output_dir()))
    print(f"entry.txt {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
