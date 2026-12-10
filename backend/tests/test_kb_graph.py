import pytest

from app.config import KB_DIR
from app.kb.graph import CycleError, build_graph, downstream, find_cycle
from app.kb.loader import load_kb


def test_order_puts_prerequisites_first():
    g = build_graph({"a": [], "b": ["a"], "c": ["b", "a"], "d": []})
    pos = {t: i for i, t in enumerate(g.order)}
    assert pos["a"] < pos["b"] < pos["c"]
    assert set(g.order) == {"a", "b", "c", "d"}


def test_unlocks_is_the_reverse_of_prereqs():
    g = build_graph({"a": [], "b": ["a"], "c": ["a"]})
    assert g.unlocks["a"] == ("b", "c")
    assert g.unlocks["b"] == ()


def test_downstream_follows_chains():
    g = build_graph({"a": [], "b": ["a"], "c": ["b"], "x": []})
    assert downstream(g, "a") == {"b", "c"}
    assert downstream(g, "x") == set()


def test_cycle_is_reported_as_a_path():
    assert find_cycle({"a": ("c",), "b": ("a",), "c": ("b",)}) in (
        ["a", "c", "b", "a"],
        ["b", "a", "c", "b"],
        ["c", "b", "a", "c"],
    )
    with pytest.raises(CycleError):
        build_graph({"a": ["b"], "b": ["a"]})


def test_real_kb_graph_covers_every_topic():
    kb = load_kb(KB_DIR)
    g = build_graph({t.id: list(t.prereqs) for t in kb.topics})
    assert len(g.order) == len(kb.topics)
    # Network+ critical path from the placement: OSI before subnetting.
    assert g.order.index("net.osi_tcpip") < g.order.index("net.subnetting")
