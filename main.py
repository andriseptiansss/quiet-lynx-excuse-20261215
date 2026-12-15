import os

LINE = "Sorry I'm late, at 7:12 my neighbor's kid locked my bike to his tricycle with a pink cable lock and charged me 3 Oreos to open it."


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
