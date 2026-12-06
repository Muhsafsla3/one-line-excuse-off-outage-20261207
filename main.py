import os

ENTRY_LINE = (
    "I purged the prod cache at 03:14 UTC to help; "
    "the database then met every user personally, simultaneously."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    return ENTRY_LINE


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def write_entry():
    ensure_output_dir()
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text())


def main():
    write_entry()


if __name__ == "__main__":
    main()
