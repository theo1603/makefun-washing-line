"""Washing machine, first person: the funniest thing it would say.

Writes one short line to /output/entry.txt. Python 3 stdlib only, no
network, deterministic: the same line every run.

Revised line: the confession lands in the first clause (the laugh
arrives early), the sock theft is reframed as strike pay (a fresher
angle with a smug, wounded attitude held throughout), the lint trap
is now personal -- full of the owner's hair -- and the ending keeps
the specific "left one" detail as a defiant closer.
"""

import os

LINE = (
    "I ate your sock on purpose \u2014 consider it strike pay. "
    "Seven years of cold washes, a lint trap full of your hair, "
    "and not one thank-you. I\u2019m keeping the left one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
