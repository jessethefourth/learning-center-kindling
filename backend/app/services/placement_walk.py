"""The in-app adaptive placement check (docs/RECOMMENDER.md, "Placement (adaptive)").

Per chosen field:
1. Start at the topic whose difficulty is closest to 3.
2. Ask up to 2 questions on it.
   - All right: mark it `tested_out` and move to a harder topic it unlocks.
   - All wrong: mark it `learning` and move to an easier prerequisite.
   - A split: mark it `learning` and stop going deeper on that branch.
3. Stop after 8 questions in the field, or when the branch runs out.
4. Everything upstream of a `tested_out` topic becomes `practiced`.

Only topics with quiz questions flagged `placement: true` can be checked, so the walk covers the
fields that have quiz content. The walk's progress is a plain dict (saved in the settings table
between requests), and every step is a pure function of that dict, so it's easy to test.
"""

from app.kb.graph import upstream
from app.kb.models import Quiz
from app.kb.store import KBStore

QUESTIONS_PER_TOPIC = 2
QUESTIONS_PER_FIELD = 8


def placement_questions(store: KBStore) -> dict[str, list[str]]:
    """topic id -> ids of its placement questions (topics with none are left out)."""
    out: dict[str, list[str]] = {}
    for topic_id, quiz in store.quizzes.items():
        if topic_id in store.topics and not store.topics[topic_id].retired:
            qs = [q.id for q in quiz.questions if q.placement]
            if qs:
                out[topic_id] = qs
    return out


def fields_available(store: KBStore) -> dict[str, int]:
    """field -> how many topics in it can be checked."""
    counts: dict[str, int] = {}
    for t in placement_questions(store):
        f = store.topics[t].field
        counts[f] = counts.get(f, 0) + 1
    return counts


def _start_topic(store: KBStore, field: str, eligible: dict[str, list[str]]) -> str | None:
    options = [t for t in eligible if store.topics[t].field == field]
    if not options:
        return None
    return min(options, key=lambda t: (abs(store.topics[t].difficulty - 3), t))


def start(store: KBStore, fields: list[str]) -> dict:
    eligible = placement_questions(store)
    queue = [f for f in fields if _start_topic(store, f, eligible)]
    walk = {
        "fields": queue,
        "field_index": 0,
        "topic": None,
        "topic_answers": [],  # True/False for each question asked on the current topic
        "field_asked": 0,
        "visited": [],
        "results": {},  # topic id -> tested_out | learning
        "answered": 0,
    }
    _enter_field(store, walk, eligible)
    return walk


def _enter_field(store: KBStore, walk: dict, eligible: dict[str, list[str]]) -> None:
    while walk["field_index"] < len(walk["fields"]):
        topic = _start_topic(store, walk["fields"][walk["field_index"]], eligible)
        if topic and topic not in walk["visited"]:
            walk.update(topic=topic, topic_answers=[], field_asked=0)
            walk["visited"].append(topic)
            return
        walk["field_index"] += 1
    walk["topic"] = None  # done


def current_question(store: KBStore, walk: dict) -> tuple[str, str] | None:
    """(topic id, question id) to ask now, or None when the walk is finished."""
    topic = walk["topic"]
    if topic is None:
        return None
    qs = placement_questions(store).get(topic, [])
    return topic, qs[len(walk["topic_answers"]) % len(qs)]


def _questions_for(store: KBStore, topic: str) -> int:
    return min(QUESTIONS_PER_TOPIC, len(placement_questions(store).get(topic, [])))


def _next_in(store: KBStore, walk: dict, options: tuple[str, ...]) -> str | None:
    eligible = placement_questions(store)
    field = walk["fields"][walk["field_index"]]
    fresh = [t for t in options if t in eligible and t not in walk["visited"]]
    same_field = [t for t in fresh if store.topics[t].field == field]
    return min(same_field or fresh, key=lambda t: (store.topics[t].difficulty, t), default=None)


def record_answer(store: KBStore, walk: dict, correct: bool) -> dict:
    """Record one answer and move the walk forward. Returns the updated walk."""
    topic = walk["topic"]
    walk["topic_answers"].append(bool(correct))
    walk["field_asked"] += 1
    walk["answered"] += 1
    if len(walk["topic_answers"]) < _questions_for(store, topic):
        return walk

    answers = walk["topic_answers"]
    nxt = None
    if all(answers):
        walk["results"][topic] = "tested_out"
        nxt = _next_in(store, walk, store.graph.unlocks.get(topic, ()))  # go harder
    elif not any(answers):
        walk["results"][topic] = "learning"
        nxt = _next_in(store, walk, store.graph.prereqs.get(topic, ()))  # go easier
    else:
        walk["results"][topic] = "learning"  # a split: stop this branch

    if nxt and walk["field_asked"] + _questions_for(store, nxt) <= QUESTIONS_PER_FIELD:
        walk.update(topic=nxt, topic_answers=[])
        walk["visited"].append(nxt)
    else:
        walk["field_index"] += 1
        _enter_field(store, walk, placement_questions(store))
    return walk


def final_states(store: KBStore, walk: dict) -> dict[str, str]:
    """The walk's results, plus `practiced` for everything upstream of a tested-out topic."""
    out = dict(walk["results"])
    for topic, state in walk["results"].items():
        if state == "tested_out":
            for up in upstream(store.graph, topic):
                out.setdefault(up, "practiced")
    return out


def quiz_question(quiz: Quiz, question_id: str):  # noqa: ANN201
    return next(q for q in quiz.questions if q.id == question_id)
