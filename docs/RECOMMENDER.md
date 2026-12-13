# Recommender: "what should I learn next?"

## Candidates
A topic is a candidate when its state is `unknown` or `learning` and it's **ready**: every prerequisite
is `practiced`, `mastered` or `tested_out`. A topic with one prerequisite still missing goes on
a separate "almost unlocked" list, so the owner can see what's coming.

## Score
Each factor is normalized to 0–1. Factors with raw values (career_pull, value_per_effort, leverage) are divided by the largest value among the current candidates, so the best candidate scores 1.0. The final score is a weighted sum, using weights from settings
(defaults below) that the user can change with sliders.

| Factor | Default weight | How it's computed |
| --- | --- | --- |
| `career_pull` | 0.25 | Highest, over the active career goals, of (share of that career's required hours this topic covers) × (career priority, 0–1). A career's required hours include the prerequisite chains of its `required_topics` (clarified 2026-12-10: you can't reach `net.subnetting` without `net.osi_tcpip`) |
| `value_per_effort` | 0.20 | `utility / effort`, scaled to 0–1 across candidates (see below) |
| `bridge_bonus` | 0.15 | 1.0 if the topic is in a bridge whose other fields include one where the user has mastered 2 or more topics; 0.5 for a bridge into an untouched field; otherwise 0 |
| `interest` | 0.15 | Average self-rating and completion rate in this topic's field (from activity), mixed with the placement interview answer. New users start from the interview only |
| `leverage` | 0.10 | How many not-yet-learned topics this one unlocks, directly or indirectly, normalized |
| `balance` | 0.10 | Higher for fields the user hasn't touched in the last 7 days; lower for the field used most this week |
| `freshness` | 0.05 | A small random jitter (seeded per day) so the list doesn't feel static |

Review cards that are due are **not** scored. They always come first on the Today screen.

### Utility (usefulness to society)
Stored per topic in `kb/topics/*.yaml` as `utility: {everyday, civic, demand}`, each 0–5, plus a `utility_note`.
- `everyday`: how useful it is in ordinary life (e.g. personal finance 5, Byzantine coinage 1).
- `civic`: how much it helps other people or society (e.g. electrical safety, cybersecurity, food safety rate high).
- `demand`: labor-market demand for the careers it feeds. Use Bureau of Labor Statistics Occupational Outlook data when available, and cite it in `utility_note`.
`utility = (everyday + civic + demand) / 15`.

### Effort and barrier
`effort = est_hours × tier_multiplier[barrier_tier]`, with multipliers from `kb/barrier_tiers.yaml`.
Topics are mostly tier 0 (free self-study). Careers and certifications carry their own tiers, and a topic
inherits its career's tier only for `career_pull` display, not for effort.

### "Why" text
Build it from the two largest weighted contributions, for example:
"Unlocks 6 topics and sits on your Network+ path." or
"Bridges electrical and networking, both fields you're active in."

## Today screen assembly (for a time budget of M minutes)
1. Due reviews: up to 35% of M, at about 1 minute per card. Quiz cards first, then your own phrase cards in
   whatever review time is left.
1b. Outside course (e.g. Assimil), when M ≥ 30: today's new lesson (20 min), plus 10 min once the active wave is
   open. Skipped once you've ticked a new lesson today, or when the course is hidden from Today.
2. Continue: the in-progress topic with the highest score, taking the next lesson chunk (up to 40% of M).
3. Wildcard bridge: the top-scoring bridge candidate, when M ≥ 30.
4. News: 3–5 stories tagged to `learning` or `mastered` topics, with Spanish items included when Spanish is active.
5. Any remaining time goes to the next recommendation.
If M ≥ 120, add one "apply it" task.

## Placement (adaptive)
For each field the user picks during the interview:
1. Start at the topic whose difficulty is closest to 3.
2. Ask 2 questions. If both are right, mark that topic `tested_out` and move to a harder topic down the unlock chain. If both are wrong, move to an easier prerequisite. If it's a split, mark `learning` and stop going deeper on that branch.
3. Stop after about 8 questions per field, or when the branch runs out.
4. Mark everything upstream of a `tested_out` topic as `practiced`.
Topics tagged `baseline: aplus` start as `practiced` and are confirmed with 1 question each.

## Tests
Unit-test each factor separately, the readiness rule, cycle-free traversal, the Today budget split and the placement walk.
