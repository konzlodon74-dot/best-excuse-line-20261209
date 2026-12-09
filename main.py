import os

LINE = "A pigeon flew through my open window, sat on my keyboard, and replaced the whole file with 400 pages of gggg five minutes before I sent it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
