"""One Emoji for the Market Today — entry for make.fun.

No words, no numbers, no chart: today's market, read honestly, is
a roller coaster — the climb everyone photographs, the drop
everyone feels in their stomach. This program writes exactly one
emoji, and nothing else, to entry.txt in the output folder.
"""

import os

READ = "\U0001f3a2"  # roller coaster: up like a thrill, down like one too
OUT_FILE = "entry.txt"


def the_read():
    """Return the single emoji, having checked it travels alone.

    A dip, a climb, a loop, and everyone holding on: one symbol
    is the whole market commentary, so it had better be the
    right one.
    """
    if len(READ) != 1:
        raise ValueError("the read is exactly one emoji")
    if READ.strip() != READ:
        raise ValueError("no whitespace rides along")
    return READ


def post(folder):
    """Write the emoji into folder/entry.txt, UTF-8, nothing more."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, OUT_FILE), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(the_read())


def main():
    # The harness names the folder through MAKEFUN_OUTPUT_DIR;
    # /output is the fallback for running this file by hand.
    post(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
