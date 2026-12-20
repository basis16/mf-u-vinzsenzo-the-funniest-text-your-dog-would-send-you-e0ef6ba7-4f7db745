"""Write one dog text message to /output/entry.txt."""

import os

ENTRY = (
    "you said 'be right back' 4 hours ago. that's 28 dog hours. "
    "I've started a new life with the mailman - he has biscuits and no vacuum"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
