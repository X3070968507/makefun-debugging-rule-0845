"""The One-Sentence Debugging Rule entry."""

ENTRY = "If it 'works on retry,' it's not fixed: log the seed, clock, and env, replay the failure 100x, and don't merge until the first run fails on command."


def main() -> None:
    print(ENTRY)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
