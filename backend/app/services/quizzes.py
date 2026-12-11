"""Quiz grading, done on the server.

The browser gets the questions *without* answers or explanations. It sends back what you chose,
and only then does the server say what was right and why. If the answers were sent ahead of
time, anyone (or any browser extension) could read them in the page's network traffic.
"""

import random
from dataclasses import dataclass

from app.kb.models import Quiz, QuizQuestion

PASS_MARK = 0.8  # 80% or more on a test-out marks the topic `tested_out` (docs/SPEC.md)

Answer = str | list[str]


def normalize(text: str) -> str:
    """Compare short answers ignoring case and extra spaces: ' /26 ' matches '/26'."""
    return " ".join(text.casefold().split())


def is_correct(q: QuizQuestion, given: Answer | None) -> bool:
    if given is None:
        return False
    if q.kind == "order":
        return isinstance(given, list) and given == list(q.answer)
    if not isinstance(given, str) or not isinstance(q.answer, str):
        return False
    if q.kind == "multiple_choice":
        return given == q.answer
    return normalize(given) == normalize(q.answer)


def public_choices(q: QuizQuestion) -> list[str]:
    """Shuffle "put these in order" items, so the file's order doesn't give the answer away."""
    if q.kind != "order":
        return list(q.choices)
    items = list(q.choices)
    random.Random(q.id).shuffle(items)  # noqa: S311 - a fixed shuffle, not a secret
    if items == list(q.answer) and len(items) > 1:
        items = items[1:] + items[:1]
    return items


def public_question(q: QuizQuestion) -> dict:
    return {
        "id": q.id,
        "kind": q.kind,
        "difficulty": q.difficulty,
        "prompt": q.prompt,
        "choices": public_choices(q),
    }


@dataclass
class QuestionResult:
    id: str
    correct: bool
    given: Answer | None
    answer: Answer
    explanation: str


@dataclass
class QuizResult:
    score: float  # 0-1
    correct: int
    total: int
    results: list[QuestionResult]

    @property
    def passed(self) -> bool:
        return self.score >= PASS_MARK


def grade(quiz: Quiz, answers: dict[str, Answer]) -> QuizResult:
    results = [
        QuestionResult(
            q.id, is_correct(q, answers.get(q.id)), answers.get(q.id), q.answer, q.explanation
        )
        for q in quiz.questions
    ]
    right = sum(r.correct for r in results)
    return QuizResult(
        score=right / len(results), correct=right, total=len(results), results=results
    )
