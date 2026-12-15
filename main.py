import os

LINE = (
    "Good morning! I brought receipts: at 11:47 P.M. "
    "you insisted 5 A.M. was a great idea."
)

assert 1 <= len(LINE) <= 140
assert LINE.endswith(".")


def main():
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
