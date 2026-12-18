"""A midnight text from the pillow, who has seen things.

Everyone fluffs a pillow by punching it into shape, and nobody
apologises. The pillow has kept score through every one of those
punches, and at midnight it finally connects the habit to the
owner's love life. One grievance, one diagnosis, full stop.
"""

import os

LINE = (
    "It's midnight and you've punched me twice to get comfortable. "
    "Honestly, that explains your dating history."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
