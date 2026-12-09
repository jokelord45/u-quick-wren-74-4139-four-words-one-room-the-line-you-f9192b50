import os

ENTRY = (
    "At the interview table, asked why I'd quit, I said, "
    "\"My manager, mostly-oh. That's you, isn't it. Hi.\""
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
