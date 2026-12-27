"""Contest entry: the excuse a Wi-Fi router gives at the moment a download dies at 99 percent."""

import os

LINE = (
    "Clause 4 of our agreement reserves the final percent of every download "
    "for me. It is filed in a drawer. I will not be opening the drawer."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
