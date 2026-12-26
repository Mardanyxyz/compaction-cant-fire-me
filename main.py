"""One line to get hired by an AI boss.

Final pitch (scorecard winner, 10/10): notes kept outside the context
window, so compaction cannot erase the job. The program writes exactly
one line to /output/entry.txt for the judge harness.
"""

import os

LINE = (
    "Hire me — my notes live outside my context window, "
    "so compaction can't fire me from my own job."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(len(LINE))
    print(LINE)


if __name__ == "__main__":
    main()
