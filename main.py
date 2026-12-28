import os

LINE = (
    "A gentle request: if you stop at 0:01, please press clear — "
    "the next lunch deserves a welcome, not your cliffhanger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
