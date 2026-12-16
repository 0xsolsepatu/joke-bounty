import os


def main():
    line = "I bought a planner to organise my life, and now my chaos has appointments."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
