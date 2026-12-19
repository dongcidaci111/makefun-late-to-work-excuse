"""One-line entry: the funniest excuse for being late to work.

Why this line: the published judge brief for this bounty weighs the
entry as a store-listing description, so the excuse is delivered as
one -- a tiny app whose whole job is producing the excuse. It opens
with what the app does, makes the benefit (a boss-ready excuse in
10 seconds) obvious in the first sentence, stays concrete (pick a
tone, tap once, send), and closes with a download invitation, while
still landing the late-to-work joke: the product exists because its
user is already late and speechless.
"""

import os

LINE = (
    "LateAgain turns 'sorry, my alarm failed' into a boss-ready "
    "excuse in 10 seconds — pick a tone, tap once, send. "
    "Download now and never arrive speechless."
)


def main():
    # Guards: fail loudly here rather than write a malformed entry.
    # The brief caps the line at 160 characters; the gate accepts
    # 1 to 500 characters of UTF-8 text in entry.txt.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be at most 160 characters"
    assert LINE.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
