import os

LINE = (
    "I told Denise in HR you'd died peacefully at 6:47, "
    "so waking you would've meant explaining the already-ordered sympathy muffins."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
