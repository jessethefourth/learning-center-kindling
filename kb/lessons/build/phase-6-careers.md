---
id: build.phase6_careers
title: "Careers and certifications: derived numbers and facts you can trust"
teaches: [web.databases_sql, web.react, web.testing, sec.fundamentals]
phase: 6
est_minutes: 35
---

## What we built
The **Careers** page shows each career you're considering, sorted by the priority you gave it. Each
card shows:
- a **readiness** bar: how much of the path you've already covered, weighted by hours
- the next topics on that path, marking which you could start today
- a **certification roadmap**

Click a certification to see its exam codes and dates. They're shown only when the record has been
checked against the issuer and carries a date and a source link. The **IT + electrical overlap** tab
lists careers that use both sides of your toolbox.

## The key idea: derived values and provenance
**Derived values.** Readiness isn't stored anywhere. It's *calculated* each time from things that are
stored: your mastery states and each topic's hours. It's like food cost on a menu. You don't write it
down once and hope it stays right; you compute it from current ingredient prices. If you mark a topic
mastered, every readiness bar that includes it moves on its own.

**Provenance** means "where did this fact come from, and when?" A recipe card that says "bake at 425°F"
is more trustworthy if it says *whose* recipe it is and that it was tested last month. Kindling applies
that rule to certification facts. An exam code without a source and a date is a rumor, so it isn't
shown.

## Look at the code

**1. Readiness, weighted by hours (`backend/app/services/careers.py`)**
```python
needed = [t for t in graph.order if t in with_prerequisites(graph, career.required_topics) ...]
done = [t for t in needed if mastery.get(t, "unknown") in DONE]
percent = round(100 * hours_done / hours_total, 1)
```
- A 10-hour topic moves the bar more than a 2-hour one, which reflects the real work left.
- `with_prerequisites` is the same rule the recommender learned in Phase 3: foundations count toward
  the career.

**2. Facts only with a source (`backend/app/api/careers.py`)**
```python
if not cert_is_verified(c):
    return base          # title and issuer only
...
"exams": [...], "verified_on": c.verified_on, "sources": list(c.sources)
```
The server leaves the facts out of unverified records entirely, so the page *can't* show them by
mistake.

**3. The acceptance test**
```python
if has_facts:
    assert c["verified"] and c["verified_on"] and c["sources"], c["id"]
```
SPEC says every certification fact on screen shows its date and source. This test checks every
certification on every career, so if someone adds an exam code without a source, `make test` fails.

## Security angle
- **Integrity of information** (Security+: the "I" in the CIA triad). Wrong facts can cost money: an
  exam studied for the wrong version, or a license assumed to transfer between Pennsylvania cities when
  it doesn't. Provenance (source + date) makes facts checkable, and hiding unverified ones keeps rumors
  off the screen.
- **Least data.** The browser only receives facts it is allowed to show. The same idea as quiz answers
  in Phase 4.

## Try it
1. Open **Careers** and look at your IT → security path. Note its readiness %.
2. Open **OSI and TCP/IP models** and set it to *Practiced*. Go back to Careers.
   *Expected:* the bar moved by OSI's 4 hours, and so did every other career that builds on OSI.
   Set OSI back to what it was.
3. Click **CompTIA Security+**: you'll see both exam versions, the verified date and the source links.
   Then click **CySA+**: it's marked unverified, with no details.
4. Stretch: open `kb/certifications.yaml`, find `cert.comptia_cysa_plus`, and check CompTIA's site. To
   verify it, add `status: active`, the exam details, `sources:` and `verified_on:`, then restart
   `make api`. (Run `make kb-check` first.)

## Check yourself
1. Why is readiness calculated each time instead of stored?
2. Why weight readiness by hours instead of counting topics?
3. What does "provenance" mean for a fact?
4. Why does the *server* drop unverified facts, rather than the page hiding them?

(Also in `kb/quizzes/build.phase6_careers.yaml`.)
