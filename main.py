"""Number guessing game and text-file word analyser."""
from __future__ import annotations
import json, random, re
from collections import Counter
from pathlib import Path

def ask_int(prompt: str, low: int, high: int) -> int:
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from {low} to {high}.")

def play_game() -> None:
    levels = {"1": ("Easy", 1, 20, 8), "2": ("Medium", 1, 50, 7), "3": ("Hard", 1, 100, 6)}
    print("\nDIFFICULTY\n1. Easy (1–20, 8 attempts)\n2. Medium (1–50, 7 attempts)\n3. Hard (1–100, 6 attempts)")
    level = input("Choose: ").strip()
    if level not in levels:
        print("Invalid difficulty.")
        return
    name, low, high, limit = levels[level]
    secret = random.randint(low, high)
    print(f"\n{ name } mode: guess a number from {low} to {high}. You have {limit} attempts.")
    for attempt in range(1, limit + 1):
        guess = ask_int(f"Attempt {attempt}/{limit}: ", low, high)
        if guess == secret:
            points = (limit - attempt + 1) * 10
            print(f"Correct! You found it in {attempt} attempt(s). Score: {points}")
            return
        print("Too low." if guess < secret else "Too high.")
        if attempt < limit:
            print("Hint: the number is even." if secret % 2 == 0 else "Hint: the number is odd.")
    print(f"Game over. The number was {secret}.")

def analyse_file() -> None:
    raw_path = input("Text file path [sample_text.txt]: ").strip() or "sample_text.txt"
    path = Path(raw_path).expanduser()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"Could not read file: {exc}")
        return
    words = re.findall(r"\b[\w'-]+\b", text.lower(), flags=re.UNICODE)
    counts = Counter(words)
    lines = text.splitlines()
    print("\n" + "-"*42 + "\n             TEXT REPORT\n" + "-"*42)
    print(f"File:             {path.name}")
    print(f"Characters:       {len(text)}")
    print(f"Characters (no spaces): {len(''.join(text.split()))}")
    print(f"Lines:            {len(lines)}")
    print(f"Words:            {len(words)}")
    print(f"Unique words:     {len(counts)}")
    print("\nTop 10 words:")
    for word, count in counts.most_common(10):
        print(f"  {word:<20} {count:>5}")
    if input("\nExport report to JSON? (y/n): ").strip().lower() == "y":
        output = path.with_name(path.stem + "_word_report.json")
        report = {"file": str(path), "characters": len(text), "characters_without_whitespace": len("".join(text.split())), "lines": len(lines), "words": len(words), "unique_words": len(counts), "frequencies": dict(counts.most_common())}
        output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved: {output.resolve()}")

def main() -> None:
    while True:
        print("\n" + "="*46 + "\n       MINI PYTHON ARCADE | PROJECT 02\n" + "="*46)
        print("1. Number guessing game\n2. Word counter & frequency analyser\n0. Exit")
        choice = input("Select: ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            analyse_file()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Choose 0, 1, or 2.")

if __name__ == "__main__":
    main()
