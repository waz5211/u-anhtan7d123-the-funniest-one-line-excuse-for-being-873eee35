"""Write a one-line excuse for being late to work to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, the elevator ran a team-building exercise between floors "
    "and wouldn't budge until everyone shared a fun fact."
)


def main() -> None:
    text = EXCUSE + "\n"
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the current directory")


if __name__ == "__main__":
    main()
