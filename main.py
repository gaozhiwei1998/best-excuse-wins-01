"""Best Excuse Wins entry: writes one killer excuse line to /output/entry.txt.

The line: a deadline excuse that sounds like something a person would say
out loud -- specific (laptop updates), with a surprise turn at the end.
"""
import os

LINE = "I was going to hit the deadline, but my laptop updated, rebooted, and then updated again just to be sure."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
