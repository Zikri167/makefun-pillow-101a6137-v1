import os
import sys

ENTRY = "Enough — I'm your pillow, not your sponge: every night you drool through my left side, sweat through my right, then flip me like my dry middle owes you money."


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
