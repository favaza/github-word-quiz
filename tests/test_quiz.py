import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
import quiz


def answers(monkeypatch, *typed):
    waiting = iter(typed)

    def fake_input(_prompt):
        try:
            return next(waiting)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", fake_input)


def test_all_correct_answers_give_full_marks(monkeypatch, capsys):
    correct = [item["answer"] for item in quiz.load_questions()]
    answers(monkeypatch, *correct)
    assert quiz.main([]) == 0
    assert "Your score: 5 out of 5" in capsys.readouterr().out


def test_a_wrong_answer_shows_the_right_one(monkeypatch, capsys):
    answers(monkeypatch, "b", "b", "c", "a", "c")
    assert quiz.main([]) == 0
    shown = capsys.readouterr().out
    assert "Not quite. The answer is a." in shown
    assert "Your score: 4 out of 5" in shown


def test_other_letters_are_asked_again(monkeypatch, capsys):
    answers(monkeypatch, "hello", "", " A ")
    assert quiz.ask_player() == "a"
    assert capsys.readouterr().out.count("Please type a, b or c.") == 2


def test_the_demo_plays_by_itself_and_says_so(capsys):
    assert quiz.main(["--demo"]) == 0
    shown = capsys.readouterr().out
    assert "[DEMO: the answers are filled in for you]" in shown
    assert "Your score: 5 out of 5" in shown


def test_leaving_early_is_not_an_error_message(monkeypatch, capsys):
    answers(monkeypatch, "a")
    assert quiz.main([]) == 1
    assert "Quiz stopped." in capsys.readouterr().out


def test_a_damaged_question_is_found(tmp_path):
    path = tmp_path / "questions.json"
    options = {"a": "1", "b": "2", "c": "3"}
    path.write_text(json.dumps([{"question": "?", "options": options, "answer": "d", "why": ""}]))
    with pytest.raises(ValueError, match="Question 1"):
        quiz.load_questions(path)
