"""Best Excuse Wins entry: writes one killer excuse line to /output/entry.txt.

The line: a deadline excuse that sounds like something a person would say
out loud -- specific (laptop updates), with a surprise turn at the end.
"""
import os

LINE = "I was going to hit the deadline, but my laptop updated, rebooted, and then updated again just to be sure."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
