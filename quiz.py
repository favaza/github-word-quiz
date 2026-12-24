"""GitHub Word Quiz: a small game to try after you clone this project."""

import argparse
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
CHOICES = ("a", "b", "c")


def load_questions(path=DATA / "questions.json"):
    questions = json.loads(path.read_text(encoding="utf-8"))
    for number, item in enumerate(questions, 1):
        if tuple(item["options"]) != CHOICES or item["answer"] not in CHOICES:
            raise ValueError(f"Question {number} needs options a, b and c, and one answer.")
    return questions


def ask_player(prompt="Your answer (a, b or c): "):
    while True:
        answer = input(prompt).strip().lower()
        if answer in CHOICES:
            return answer
        print("Please type a, b or c.")


def play(questions, get_answer):
    """Ask every question and return the number of correct answers."""
    score = 0
    for number, item in enumerate(questions, 1):
        print(f"\nQuestion {number}: {item['question']}")
        for letter, text in item["options"].items():
            print(f"  {letter}) {text}")
        if get_answer(item) == item["answer"]:
            score += 1
            print("Correct!", item["why"])
        else:
            print(f"Not quite. The answer is {item['answer']}.", item["why"])
    return score


def sample_answer(item):
    print(f"Sample answer: {item['answer']}")
    return item["answer"]


def main(arguments=None):
    parser = argparse.ArgumentParser(description="A small quiz about GitHub words.")
    parser.add_argument("--demo", action="store_true", help="play by itself with sample answers")
    options = parser.parse_args(arguments)

    print((DATA / "welcome.txt").read_text(encoding="utf-8").strip())
    if options.demo:
        print("[DEMO: the answers are filled in for you]")
    questions = load_questions()
    try:
        score = play(questions, sample_answer if options.demo else lambda _item: ask_player())
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz stopped. See you next time!")
        return 1
    print(f"\nYour score: {score} out of {len(questions)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
