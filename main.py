"""Write one bathroom-mirror note to the output directory.

The note is fixed text: the same line on every run, so the entry is
deterministic. It is written to entry.txt inside $MAKEFUN_OUTPUT_DIR
when that variable is set, and to /output otherwise, which is where
the grader looks for it. Nothing is written into this repository.
"""

import os

# One line, 87 characters: a real note, with the glasses sitting on it.
NOTE = "Morning, love. I put your glasses where you'll actually find them: on top of this note."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
