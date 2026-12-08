"""Fresh-start advice, one line.

Writes a single sentence of practical advice for someone starting
over to /output/entry.txt. The line names three small, finishable
actions, then frames a fresh start as those small finished things
repeated. The line is written exactly as chosen, with no trailing
newline, so the file holds one sentence and nothing else.
"""

import os

ENTRY = (
    "Pack one box, make one call, take one walk \u2014 "
    "a fresh start is just one small finished thing, repeated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
