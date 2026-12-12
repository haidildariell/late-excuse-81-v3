"""One-line excuse entry writer (deterministic, stdlib only)."""

ENTRY = "I helped a stranger carry a teal couch up 4 flights, then back down. Wrong building."


def validate(text: str) -> str:
    cleaned = " ".join(text.split())
    if not cleaned or len(cleaned) > 120:
        raise ValueError("entry must be one line of at most 120 characters")
    return cleaned


def write_best_effort(path: str, text: str) -> bool:
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return True
    except OSError:
        return False


def main() -> None:
    import os

    text = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    write_best_effort("/output/entry.txt", text)
    write_best_effort("entry.txt", text)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
