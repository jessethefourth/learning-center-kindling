"""Outside courses (kb/courses.yaml): which lesson is next, in each wave.

Two-wave courses such as Assimil work like this:
- Passive wave: one new lesson a day, in order (1, 2, 3, ...).
- Active wave: once passive lesson `active_wave_from` (e.g. 50) is done, you also redo an early
  lesson actively, starting at 1. It trails the passive wave by `active_wave_from - 1` lessons, so
  after passive lesson 55 you may do active lessons up to 6.
- Once the passive wave reaches the end, the active wave may catch up all the way.

Everything here is a pure function of the course and the set of lessons you've ticked.
"""

from dataclasses import dataclass

from app.kb.models import Course


@dataclass(frozen=True)
class CourseState:
    passive_done: int  # how many passive lessons are ticked
    active_done: int
    next_passive: int | None  # None when the passive wave is finished
    next_active: int | None  # None when no active lesson is allowed yet (or all are done)
    active_open: bool  # has the active wave started?
    active_limit: int  # the highest active lesson allowed right now (0 = none)


def active_limit(course: Course, passive: set[int]) -> int:
    """The highest lesson the active wave may reach, given the passive lessons done."""
    start = course.active_wave_from
    if start is None or start not in passive:
        return 0
    if all(n in passive for n in range(1, course.lessons + 1)):
        return course.lessons  # passive wave finished: catch up to the end
    lag = start - 1
    return max(0, max(passive) - lag)


def state(course: Course, passive: set[int], active: set[int]) -> CourseState:
    passive = {n for n in passive if 1 <= n <= course.lessons}
    active = {n for n in active if 1 <= n <= course.lessons}
    next_passive = next((n for n in range(1, course.lessons + 1) if n not in passive), None)
    limit = active_limit(course, passive)
    next_active = next((n for n in range(1, limit + 1) if n not in active), None)
    return CourseState(
        passive_done=len(passive),
        active_done=len(active),
        next_passive=next_passive,
        next_active=next_active,
        active_open=limit > 0,
        active_limit=limit,
    )


@dataclass(frozen=True)
class TodaySlot:
    """What the Today screen should suggest for a course, or None when nothing is due."""

    minutes: int
    passive: int | None
    active: int | None


def today_slot(course: Course, st: CourseState, ticked_today: bool) -> TodaySlot | None:
    """One new lesson a day (plus one active review when the wave is open).

    `ticked_today` is True once you've ticked any passive lesson today: the method is a lesson a
    day, so the slot disappears until tomorrow.
    """
    if ticked_today:
        return None
    if st.next_passive is None and st.next_active is None:
        return None
    minutes = (course.minutes_per_lesson if st.next_passive else 0) + (
        course.active_minutes if st.next_active else 0
    )
    return TodaySlot(minutes=minutes, passive=st.next_passive, active=st.next_active)


def slot_title(course: Course, slot: TodaySlot) -> str:
    short = course.title.split(" (")[0]
    parts = []
    if slot.passive:
        parts.append(f"lesson {slot.passive}")
    if slot.active:
        label = "active review of lesson" if parts else "active lesson"
        parts.append(f"{label} {slot.active}")
    return f"{short}: " + " + ".join(parts)
