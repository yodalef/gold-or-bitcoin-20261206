# Gold or Bitcoin: One Line, One Year Out: one line naming gold or Bitcoin as the better store of value a year from today, with a reason, for the make.fun competition.
# The pick is gold: Bitcoin's year is spent answering the quantum question, while gold's supply and buyers do not change.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Gold: while Bitcoin spends the year proving its cryptography still holds, gold supply stays fixed and central banks keep buying."
LIMIT = 140


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
