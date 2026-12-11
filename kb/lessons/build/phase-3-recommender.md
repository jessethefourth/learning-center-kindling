---
id: build.phase3_recommender
title: "How the app decides what you should learn next"
teaches: [web.python_basics, web.testing, web.react, sec.appsec_owasp, math.algebra]
phase: 3
est_minutes: 45
---

## What we built
Kindling now has opinions. The **Next** screen ranks every topic you're ready for and shows what each
score is made of, as a colored bar. Seven sliders let you decide what matters most, such as career
pull, usefulness for the time, and bridges between fields. The new home screen, **Today**, asks how
much time you have and builds a session that fits: reviews first, then the topic you're in the middle of, a
wildcard bridge, news, and whatever comes next. Reviews and news fill in when Phases 4 and 5 land.

## The key idea: a weighted scorecard
When a restaurant chooses a supplier, nobody picks on price alone. You score each one on price, quality,
reliability and delivery time. You decide how much each criterion matters (the **weights**, which add up
to about 1). Then each supplier's total is:

`total = price_score × 0.3 + quality_score × 0.4 + reliability_score × 0.2 + delivery_score × 0.1`

That's exactly what the recommender does for topics, with seven criteria ("factors"):

| Factor | Asks |
| --- | --- |
| Career pull | Does it move me along a career I care about? |
| Value for effort | How useful is it for the hours it takes? |
| Bridge bonus | Does it connect a field I know to another? |
| Interest | Is it in a field I enjoy? |
| Leverage | How many topics does it open up? |
| Balance | Have I neglected this field this week? |
| Freshness | A small daily shuffle |

Every factor is squeezed into the range 0 to 1 first (**normalized**). Otherwise a factor measured in
hours would drown out a factor measured in stars. The two biggest weighted pieces become the
"why" sentence you see on each card.

## Look at the code

**1. Readiness: the gate before scoring (`backend/app/services/recommender.py`)**
```python
def candidates(inp: Inputs) -> list[str]:
    return [
        t
        for t in inp.graph.order
        if not inp.topics[t].retired and state_of(inp, t) in OPEN and not missing_prereqs(inp, t)
    ]
```
- A topic is only scored if you haven't learned it yet (`OPEN`) **and** nothing it needs is missing.
- It's like a breaker panel: a downstream circuit only gets power if every breaker upstream is on.

**2. One factor, as a pure function**
```python
def leverage_raw(inp: Inputs, topic_id: str) -> int:
    return sum(state_of(inp, d) not in DONE for d in downstream(inp.graph, topic_id))
```
- "Of everything this topic unlocks, directly or indirectly, how much haven't I learned yet?"
- It reads only its inputs and changes nothing, so a test can hand it a tiny 8-topic graph and check
  the answer: `tests/test_recommender.py::test_leverage_counts_unlearned_downstream_topics`.

**3. The weighted sum**
```python
contributions = {f: round(factors[f] * weights[f], 4) for f in FACTORS}
...
score=round(sum(contributions.values()), 4),
```
- Each factor value times its slider weight gives its contribution. The score is the total. The colored bar
  on each card is these contributions, laid end to end.

**4. Never trust the browser with the math (`backend/app/api/recommend.py`)**
```python
class SettingsUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    weights: WeightsIn | None = None
    weekly_hours: Annotated[float, Field(gt=0, le=80)] | None = None
```
- The browser can only send *weights* (each between 0 and 1) and a few named settings. It can never
  send a score, or a setting like `placement_imported_on`. A test tries exactly that and gets 422.

## A bug the numbers caught
The first real run put **OSI and TCP/IP** in 18th place, even though it's the foundation of your
Network+ path. Printing the factor breakdown showed why: the career lists `net.subnetting` as required,
but not the OSI model it's built on, so OSI got zero career pull. The fix counts a career's
*prerequisite chain* toward its required hours. You can't reach subnetting without OSI, so those hours
really are part of the career. OSI moved to 3rd. The lesson: when a ranking looks wrong, print what it's
made of before changing the weights.

## Security angle
- **Business-logic testing** (Security+: application security). Bugs aren't always crashes. A recommender
  that silently ignores a career is "working" code doing the wrong thing. Each rule has its own test, so a
  change that breaks one shows up immediately.
- **Don't trust client data.** All scoring happens on the server. The browser sends only bounded,
  named inputs, and unknown keys are refused. If a malicious page could set your weights, it still
  couldn't get past the CSRF guard from Phase 2.
- **Bounded inputs:** `?minutes=` must be 15–480 and `?limit=` 1–100. Absurd values get 422, so no one can
  ask the server for a billion-minute plan.

## Try it
1. On **Next**, drag *Career pull* to 0 and *Leverage* to 1. Which topics move up? Read their "why"
   lines. *Expected:* topics that unlock long chains, like Ohm's law and OSI, rise.
2. Click **Reset to defaults**.
3. On **Today**, switch between 30 min and 2 hr+. *Expected:* 2 hr+ adds an "Apply it" item and more "Next up" topics.
4. Stretch: in `backend/tests/test_recommender.py`, copy `test_leverage_counts_unlearned_downstream_topics`
   and change the mastery so the answer becomes 1. Run `make test`.
   *Hint:* mark two of the three downstream topics as `mastered`.

## Check yourself
1. Why is every factor normalized to 0–1 before weighting?
2. What makes a topic a *candidate*?
3. Why does the server, not the browser, compute the scores?
4. Why did OSI and TCP/IP first rank 18th, and what fixed it?
5. On a 2-hour session, why does the planner set aside the "apply it" minutes *before* the other slots?

(Also in `kb/quizzes/build.phase3_recommender.yaml`.)
