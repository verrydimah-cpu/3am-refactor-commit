import os

ENTRY = (
    "refactor: unified login, logout and password reset behind one cheerful "
    "door, renamed the keys after birds, and left morning-me a map drawn "
    "from memory."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
