---
id: build.phase1_kb_loader
title: "How the app reads, checks and draws its knowledge base"
teaches: [web.python_basics, web.http_apis, web.typescript, web.react, web.testing, sec.appsec_owasp]
phase: 1
est_minutes: 45
---

## What we built
Your knowledge base is a folder of plain text files (YAML). In this phase the app learned to
**read** those files, **check** them for mistakes, **serve** them to the browser, and **draw** them as
a clickable map. `make kb-check` now inspects every file and lists anything that's wrong. The backend
refuses to start if the KB is broken. The Graph screen shows all 115 topics, and clicking one opens
its page.

## The key idea: receiving inspection
When a delivery comes into a kitchen, you don't put it straight on the shelf. You check it against
the order sheet: right item, right count, right temperature, not damaged. Only then does it go into
the walk-in.

Our loader does the same with every file, in two passes:
1. **Each item on its own** (`models.py`): does this topic have a title? Is `difficulty` a whole number
   from 1 to 5? Is every keyword text? This is the "right item, right temperature" check.
2. **Against the order sheet** (`validate.py`): does every prerequisite actually exist? Does any chain
   loop back on itself? Does every certification fact list a source? This is "does this match what we
   ordered?"

Only data that passes both gets "shelved" in memory for the API to use.

**Files vs. databases:** the KB is *content* that you and Claude write and review, so it lives in
files that git can track. Your *progress* (Phase 2) changes every day, so it'll go in a database.

## Look at the code

**1. A model is a rulebook for one record (`backend/app/kb/models.py`)**
```python
class Topic(Strict):
    id: TopicId
    prereqs: list[TopicId]
    difficulty: Annotated[int, Field(ge=1, le=5)]
    keywords: list[ShortText]
```
- `id: TopicId` means the id must match the pattern `field.slug` (e.g. `net.subnetting`).
- `prereqs: list[TopicId]` means "a list, where every item is a valid topic id."
- `Field(ge=1, le=5)` means "greater than or equal to 1, less than or equal to 5."
- `Strict` (defined above it) sets `extra="forbid"`, so a typo like `prereq:` is an error instead of
  being silently ignored.

**2. Reading YAML safely (`backend/app/kb/loader.py`)**
```python
for event in yaml.parse(text, Loader=yaml.SafeLoader):
    if isinstance(event, yaml.AliasEvent):
        raise ValueError(f"line {mark.line + 1}: YAML aliases (*name) are not allowed")
return yaml.load(text, Loader=_UniqueKeySafeLoader)
```
- The first loop scans the file *before* building anything and refuses aliases (see Security angle).
- `_UniqueKeySafeLoader` is YAML's **safe** loader, plus one extra rule: the same key twice is an error.

**3. Checking references (`backend/app/kb/validate.py`)**
```python
for p in t.prereqs:
    if p == t.id:
        err(f"{where}: lists itself as a prerequisite")
    elif p not in topics:
        err(f"{where}: prerequisite '{p}' does not exist")
```
- `topics` is a dictionary of every real topic id, so `p not in topics` is a quick lookup.
- Errors go into a list instead of stopping the program, so one run shows *every* problem.

**4. A read-only API endpoint with input checking (`backend/app/api/kb.py`)**
```python
TopicIdParam = Annotated[str, Path(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$", max_length=72)]

@router.get("/topics/{topic_id}")
def get_topic(request: Request, topic_id: TopicIdParam) -> TopicDetail:
```
- `@router.get(...)` makes this function answer `GET /api/topics/<something>`. GET means "read only."
- Before the function runs, FastAPI checks `<something>` against the pattern. `<script>` or
  `../../etc/passwd` never reach our code; the browser gets a 422 ("can't process that").

**5. Turning data into a picture (`frontend/src/lib/graphElements.ts`)**
```ts
t.prereqs
  .filter((p) => shown.has(p) && shown.has(t.id))
  .map((p) => ({ group: 'edges', data: { source: p, target: t.id }, classes: 'prereq' }))
```
- For each topic, make one arrow per prerequisite, pointing from the prerequisite to the topic.
- `.filter(...)` drops arrows whose end is hidden by the field checkboxes. Without it, the graph
  library would crash on an arrow pointing at nothing. A unit test checks this.

## Security angle
- **Unsafe YAML runs code.** PyYAML's full loader will build Python objects from tags like
  `!!python/object/apply:os.system ['…']`, which means *running a command*. We only use the safe loader,
  and a test proves the trick is refused. (Security+: this is an **injection** attack through
  *deserialization*, turning stored data back into live objects.)
- **"Billion laughs."** YAML aliases let one line refer to another. Nest ten levels of "ten copies of
  the line above" and a 1 KB file becomes billions of items in memory, a **denial of service**.
  The KB never needs aliases, so we refuse them, plus any file over 1 MB.
- **Allow-list input validation.** The topic id pattern says what *is* allowed, rather than trying to
  list every bad thing. (Security+ and OWASP: input validation and allow-listing.)
- **React escapes text by default.** A topic title containing `<script>` would be shown as text, not
  run. We also ban `dangerouslySetInnerHTML` with a lint rule.
- **Fail closed.** A broken KB stops the server instead of serving half-checked data.

**A real catch:** on its first run, kb-check found `keywords: [..., 802.11]` in the Wi-Fi topic. YAML
reads an unquoted `802.11` as the *number* 802.11, not the text "802.11" (the same trap turns the
country code `NO` into "false" in YAML 1.1, the version PyYAML follows). Strict models catch this class of bug the first time.

## Try it
Add something you want to read to the graph.
1. Open `kb/topics/literature.yaml` and copy the `lit.food_writing` entry to the end of the file.
2. Change `id` to `lit.<something>` (lowercase, underscores), and set `title`, `summary` and `keywords`.
   Keep `field: lit`.
3. Run `make kb-check`, then restart `make api` and refresh the Graph.
4. **Expected:** kb-check says `116 topics`, and your new purple dot appears linked to Close reading.
5. Now break it on purpose: change its prereq to `lit.close_readin` (missing "g") and run
   `make kb-check`. **Expected:** `prerequisite 'lit.close_readin' does not exist`. Fix it, then
   commit with `git commit -am "feat(kb): add <your topic>"`.

*Hint:* if kb-check complains about a field you didn't touch, check your indentation. YAML uses
spaces, and each field must line up under `id`.

## Check yourself
These questions are also in `kb/quizzes/build.phase1_kb_loader.yaml`.
1. Why do we use `yaml.SafeLoader` instead of the full loader?
2. What does `extra="forbid"` catch that would otherwise slip through?
3. Why does the validator collect errors in a list instead of stopping at the first one?
4. A request for `/api/topics/<script>` gets a 422. Which line of code caused that, and why is it good?
5. Why does the KB live in files while your progress will live in a database?
