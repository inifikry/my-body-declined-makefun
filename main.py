import os

LINE = (
    "Sorry I'm late: I accepted the 9 a.m. invite, "
    "but my body declined without notifying the organizer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
