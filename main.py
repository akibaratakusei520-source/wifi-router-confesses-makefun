"""Your Wi-Fi Router Finally Confesses: one line to /output/entry.txt."""

import os

LINE = (
    "I wasn't slow, I was buffering your secrets - every 'no internet' "
    "was me taking a breath before carrying your 3 a.m. search history again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
