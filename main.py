"""One polite rule for the shared office microwave."""

import os

LINE = (
    "Dear colleague, please collect your lunch at the first beep \u2014 "
    "by the third, your soup is chairing a queue meeting nobody called."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
