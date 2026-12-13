import os

LINE = "★☆☆☆☆ Player saved the kingdom, married me, then spent our honeymoon reloading the wedding for a 'perfect kiss' achievement. I remember all 47 attempts."


def main() -> None:
    os.umask(0o022)
    try:
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
