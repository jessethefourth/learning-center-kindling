"""Today screen: fit a study session into M minutes (docs/RECOMMENDER.md, "Today screen assembly").

Order of the session:
1. Due reviews: up to 35% of M, about 1 minute per card. Your own phrase cards share this time
   with quiz review cards (quiz cards first).
1b. Outside courses (e.g. today's Assimil lesson), when M >= 30 and a lesson is due today.
2. Continue: the best-scoring topic you're already learning, up to 40% of M.
3. Wildcard bridge: the best-scoring bridge topic, when M >= 30.
4. News: 3-5 stories tagged to topics you're learning or have mastered.
5. If M >= 120, one "apply it" task.
6. Whatever time is left goes to the next recommendations.

Like the recommender, this is a pure function: give it the pieces, get back a plan.
"""

from dataclasses import dataclass, field

from app.services.recommender import Recommendation

REVIEW_SHARE = 0.35
CONTINUE_SHARE = 0.40
BRIDGE_SHARE = 0.20
MINUTES_PER_REVIEW = 1
MIN_CHUNK = 10  # don't schedule a topic for less than this
MIN_TAIL = 5  # ...except the very end of the session, which can be a short look ahead
APPLY_MINUTES = 20
COURSE_MIN_SESSION = 30


@dataclass
class TodayItem:
    kind: str  # review | phrase | course | continue | bridge | news | apply | next
    minutes: int
    topic_id: str | None = None
    title: str = ""
    why: str = ""
    ref: str | int | None = None  # review card, phrase card or news item id, or a course id


@dataclass
class TodayPlan:
    minutes: int
    items: list[TodayItem] = field(default_factory=list)

    @property
    def planned(self) -> int:
        return sum(i.minutes for i in self.items)


def plan_today(
    minutes: int,
    recs: list[Recommendation],
    reviews_due: list[tuple[int, str, str]],  # (card id, topic id, prompt)
    news: list[tuple[int, str, str]],  # (news id, title, why)
    phrases: list[tuple[int, str]] | None = None,  # (phrase id, front)
    courses: list[tuple[str, int, str, str]] | None = None,  # (course id, minutes, title, topic)
) -> TodayPlan:
    plan = TodayPlan(minutes=minutes)
    left = minutes
    used: set[str] = set()

    # 1. reviews
    n_reviews = min(len(reviews_due), int(minutes * REVIEW_SHARE) // MINUTES_PER_REVIEW)
    for card_id, topic_id, prompt in reviews_due[:n_reviews]:
        plan.items.append(
            TodayItem("review", MINUTES_PER_REVIEW, topic_id, prompt, "Due for review", card_id)
        )
        left -= MINUTES_PER_REVIEW
    review_budget = int(minutes * REVIEW_SHARE) // MINUTES_PER_REVIEW - n_reviews
    for phrase_id, front in (phrases or [])[: max(review_budget, 0)]:
        plan.items.append(
            TodayItem("phrase", MINUTES_PER_REVIEW, None, front, "Your phrase, due", phrase_id)
        )
        left -= MINUTES_PER_REVIEW

    # 1b. outside courses: a lesson a day, only in sessions of 30 minutes or more
    if minutes >= COURSE_MIN_SESSION:
        for course_id, m, title, topic_id in courses or []:
            if left - m < MIN_CHUNK:
                break
            plan.items.append(
                TodayItem("course", m, topic_id, title, "Today's lesson in your course", course_id)
            )
            left -= m

    # Long sessions always get an "apply it" task, so set its time aside before the other slots.
    reserve = APPLY_MINUTES if minutes >= 120 else 0
    left -= reserve

    # 2. continue what you're learning
    learning = next((r for r in recs if r.state == "learning"), None)
    if learning and left >= MIN_CHUNK:
        m = min(int(minutes * CONTINUE_SHARE), left)
        plan.items.append(TodayItem("continue", m, learning.topic_id, learning.title, learning.why))
        used.add(learning.topic_id)
        left -= m

    # 3. wildcard bridge
    if minutes >= 30 and left >= MIN_CHUNK:
        bridge = next(
            (r for r in recs if r.factors["bridge_bonus"] > 0 and r.topic_id not in used), None
        )
        if bridge:
            m = min(max(MIN_CHUNK, int(minutes * BRIDGE_SHARE)), left)
            plan.items.append(TodayItem("bridge", m, bridge.topic_id, bridge.title, bridge.why))
            used.add(bridge.topic_id)
            left -= m

    # 4. news (a minute a story)
    n_news = min(len(news), 3 if minutes < 60 else 5, max(left, 0))
    for news_id, title, why in news[:n_news]:
        plan.items.append(TodayItem("news", 1, None, title, why, news_id))
        left -= 1

    # 5. an "apply it" task for long sessions, on the topic you're continuing
    left += reserve
    if reserve:
        target = learning or next((r for r in recs if r.topic_id in used), None)
        if target:
            plan.items.append(
                TodayItem(
                    "apply",
                    APPLY_MINUTES,
                    target.topic_id,
                    target.title,
                    "Put it to work: do the lesson's “Apply it” task",
                )
            )
            left -= APPLY_MINUTES

    # 6. the rest goes to the next recommendations, in chunks of up to 30 minutes
    for r in recs:
        if left < MIN_TAIL:
            break
        if r.topic_id in used:
            continue
        m = min(30, left)
        plan.items.append(TodayItem("next", m, r.topic_id, r.title, r.why))
        used.add(r.topic_id)
        left -= m

    return plan
