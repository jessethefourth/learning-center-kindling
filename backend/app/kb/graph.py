"""The topic graph: who needs what, and what each topic unlocks.

Topics and their prerequisites form a "directed graph": arrows from a prerequisite to the topic
that needs it. It must have no cycles (A needs B, B needs A), or nothing in the loop could
ever be started.
"""

from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True)
class TopicGraph:
    prereqs: dict[str, tuple[str, ...]]  # topic -> topics it needs first
    unlocks: dict[str, tuple[str, ...]]  # topic -> topics that list it as a prerequisite
    order: tuple[str, ...]  # every topic, prerequisites always before the topics needing them


class CycleError(ValueError):
    def __init__(self, cycle: list[str]) -> None:
        super().__init__("prerequisite cycle: " + " -> ".join(cycle))
        self.cycle = cycle


def find_cycle(prereqs: dict[str, tuple[str, ...]]) -> list[str] | None:
    """Return one cycle as a path like [a, b, c, a], or None if there is none.

    Depth-first search: walk down prerequisites; if we reach a topic that's still on the current
    path, we've gone in a circle.
    """
    on_path: list[str] = []
    state: dict[str, str] = {}  # "visiting" while on the current path, "done" afterwards

    def visit(node: str) -> list[str] | None:
        state[node] = "visiting"
        on_path.append(node)
        for nxt in prereqs.get(node, ()):
            if state.get(nxt) == "visiting":
                return on_path[on_path.index(nxt) :] + [nxt]
            if nxt not in state:
                found = visit(nxt)
                if found:
                    return found
        on_path.pop()
        state[node] = "done"
        return None

    for node in sorted(prereqs):
        if node not in state:
            found = visit(node)
            if found:
                return found
    return None


def build_graph(prereqs: dict[str, list[str]]) -> TopicGraph:
    """Build the graph from {topic: [prerequisites]}. Raises CycleError if there's a cycle.

    Prerequisites that aren't themselves topics are ignored here; the validator reports them.
    """
    known = set(prereqs)
    clean = {t: tuple(p for p in ps if p in known) for t, ps in prereqs.items()}

    cycle = find_cycle(clean)
    if cycle:
        raise CycleError(cycle)

    unlocks: dict[str, list[str]] = {t: [] for t in clean}
    for topic, needs in clean.items():
        for need in needs:
            unlocks[need].append(topic)

    # Kahn's algorithm: repeatedly take a topic whose prerequisites are all already placed.
    remaining = {t: len(ps) for t, ps in clean.items()}
    ready = deque(sorted(t for t, n in remaining.items() if n == 0))
    order: list[str] = []
    while ready:
        topic = ready.popleft()
        order.append(topic)
        for nxt in sorted(unlocks[topic]):
            remaining[nxt] -= 1
            if remaining[nxt] == 0:
                ready.append(nxt)

    return TopicGraph(
        prereqs=clean,
        unlocks={t: tuple(sorted(u)) for t, u in unlocks.items()},
        order=tuple(order),
    )


def downstream(graph: TopicGraph, topic: str) -> set[str]:
    """Every topic that `topic` unlocks, directly or indirectly."""
    seen: set[str] = set()
    stack = list(graph.unlocks.get(topic, ()))
    while stack:
        nxt = stack.pop()
        if nxt not in seen:
            seen.add(nxt)
            stack.extend(graph.unlocks.get(nxt, ()))
    return seen


def upstream(graph: TopicGraph, topic: str) -> set[str]:
    """Every topic `topic` needs first, directly or indirectly (its prerequisite chain)."""
    seen: set[str] = set()
    stack = list(graph.prereqs.get(topic, ()))
    while stack:
        nxt = stack.pop()
        if nxt not in seen:
            seen.add(nxt)
            stack.extend(graph.prereqs.get(nxt, ()))
    return seen


def with_prerequisites(graph: TopicGraph, topics: list[str]) -> set[str]:
    """The topics plus everything they need first: what it really takes to learn them all."""
    out = set(topics)
    for t in topics:
        out |= upstream(graph, t)
    return out
