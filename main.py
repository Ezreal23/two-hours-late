import os

TEXT = (
    "Sorry boss, just woke up two hours late — I dreamt I came in, "
    "got praised, and my brain clocked it as attendance. Sprinting!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
