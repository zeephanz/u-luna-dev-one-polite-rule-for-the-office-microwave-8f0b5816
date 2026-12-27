#!/usr/bin/env python3
"""Oatmeal Never Ordered Curry — one polite rule for the office microwave.

Craft notes
-----------
The joke is built as a courteous office memo that slowly reveals a grievance.
It opens with exaggerated gratitude ("with deepest gratitude"), then lists
three concrete, universally recognised microwave sins in escalating order:
uncovered food, unwiped splatter, and food abandoned after the beep. The
final clause personifies the victim — the speaker's plain oatmeal — as an
innocent bystander that never ordered the curry now flavouring it. That
shift from polite instruction to wounded food is the punchline, and it lands
because every earlier detail is specific and familiar rather than generic.

Behaviour
---------
Prints the single judged line and writes it, with a trailing newline, to
``/output/entry.txt`` when that directory exists, otherwise to
``./entry.txt`` in the current working directory. Standard library only.
"""

import os

LINE = (
    "Dear colleagues, with deepest gratitude: please cover your lunch, "
    "wipe the splatter, and claim it at the beep — our oatmeal never "
    "ordered your curry."
)


def output_path() -> str:
    """Return the preferred entry path, falling back to the local directory."""
    return "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"


def main() -> None:
    """Write the judged line to the output file and echo it to stdout.

    The line is a single sentence by design: the memo-like setup and the
    oatmeal punchline must arrive in one breath, with no line breaks.
    """
    assert "\n" not in LINE, "entry must stay on one line"
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
