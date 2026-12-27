import os
import sys

ENTRY = "Every night I drool through the left side of my pillow, sweat through the right, then flip it over like the dry middle owes me money."


def write_entry(path):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def main():
    if len(sys.argv) > 1:
        write_entry(sys.argv[1])
        return
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("entry.txt")


if __name__ == "__main__":
    main()
