"""Write the 5 A.M. alarm clock's text to /output/entry.txt."""

import os

TEXT = (
    "5:00 A.M. — I did my one job perfectly, which is more than "
    "either of us expects from you today."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
