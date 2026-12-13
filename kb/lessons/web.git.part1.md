---
id: lesson.web_git.part1
topic: web.git
part: 1
title: "Git: commits, branches, .gitignore and undoing mistakes"
est_minutes: 40
sources:
  - https://git-scm.com/book/en/v2
  - https://git-scm.com/docs/gitignore
  - https://git-scm.com/docs/git-restore
  - https://git-scm.com/docs/git-revert
  - https://www.conventionalcommits.org/en/v1.0.0/
---

## Learn
**Git** is a version control system: a program that records snapshots of a folder of files over time,
so you can see what changed, when, why, and go back. The folder plus its history is a **repository**
("repo"). Kindling itself is a Git repo, and every feature you've watched being built is in its history.

### The three places a change lives
| Place | What it is | Command that moves a change *into* it |
| --- | --- | --- |
| **Working tree** | The files on disk that you edit | (you edit them) |
| **Staging area** (the "index") | The list of changes you've picked for the next snapshot | `git add <file>` |
| **Repository** (history) | Permanent snapshots called **commits** | `git commit -m "message"` |

A **commit** is a snapshot of the whole project plus a message, an author, a date and a pointer to the
commit before it. Each one has an ID (a hash, shortened to 7 characters like `3e795e7`). Because each
commit points to its parent, the history is a chain you can walk backwards.

**Analogy (kitchen):** the working tree is your cutting board, where you're mid-prep. Staging is the pass:
you plate only the dishes that are ready. A commit is the ticket going out, stamped with the time, and it
can't be un-sent; you can only send a correction after it.

### Branches
A **branch** is just a movable name pointing at a commit. `main` is the usual default branch. When you
commit on a branch, its name moves forward to the new commit. Making a branch (`git switch -c fix-login`)
lets you try something without touching `main`; when it works, you **merge** it back. If it fails, you
delete the branch and `main` never saw it.

### Remotes
A **remote** is another copy of the repo, usually on a server such as GitHub. `git push` sends your
commits there; `git pull` fetches theirs and merges them in. A repo can have several remotes. Kindling has
two: `origin` and `learning-center` (run `git remote -v` to see them).

### .gitignore: what Git must never track
A `.gitignore` file lists patterns for files Git should leave alone: secrets, build output, databases.
Rules worth knowing (from the official gitignore docs):
- `*` matches anything except `/`, so `*.db` matches any file ending in `.db`.
- A trailing `/` means "directories only": `node_modules/`.
- A leading `!` re-includes something an earlier pattern excluded.
- **`.gitignore` does not affect files Git already tracks.** If a secret was committed before the rule
  existed, it's still in history. You'd need `git rm --cached <file>` to stop tracking it, and the old
  commits still contain it, so a leaked secret must be **rotated** (changed), not just ignored.

### Undoing mistakes, from gentlest to strongest
| Situation | Command | What it does |
| --- | --- | --- |
| Edited a file, want the last committed version back | `git restore <file>` | Throws away unstaged edits to that file |
| Staged something by mistake | `git restore --staged <file>` | Unstages it; your edits stay on disk |
| A commit already shared was wrong | `git revert <commit>` | Adds a **new** commit that undoes it; history stays honest |
| Last commit, not yet pushed, needs a fix | `git commit --amend` | Replaces the last commit |
| "I lost a commit" | `git reflog` | Lists where your branch pointed recently, so you can find it again |

The rule of thumb: once a commit is pushed and others may have it, **revert, don't rewrite**. It's the same
idea as a bank ledger: you never erase a posted transaction, you post a reversing entry.

### Good commit messages
Kindling uses **Conventional Commits**: a type, an optional scope, then a short summary, e.g.
`fix(ui): ...` or `feat(api): ...`. Common types: `feat` (new feature), `fix` (bug fix), `docs`, `chore`
(housekeeping), `test`. The first line says *what*; the body (after a blank line) says *why*.

## Example: reading Kindling's own history
Run these in `~/Projects/kindling`:

```bash
git log --oneline | head -5      # newest five commits, one line each
git show --stat 3e795e7          # one commit: message, author, files changed
```

`git show --stat 3e795e7` shows a real bug fix:

```text
fix(ui): square buttons get a fixed width without side padding; Assimil count confirmed

Square buttons kept 22px side padding because Tailwind wrote px-[22px] after
px-0, so filled and outlined squares came out different widths (course grid).

 CLAUDE.md                             | 4 ++--
 frontend/src/components/ui/Button.tsx | 6 ++++--
 kb/courses.yaml                       | 7 +++----
```

Read it like an incident ticket: the type (`fix`) and scope (`ui`) say what kind of change it was, the body
says the root cause, and the file list shows the blast radius. `git show 3e795e7 -- frontend/src/components/ui/Button.tsx`
shows the exact lines: `-` lines were removed, `+` lines added.

Now look at Kindling's `.gitignore`:

```gitignore
.env
.env.*
data/*
!data/.gitkeep
*.sqlite
node_modules/
frontend/dist/
```

- `.env` and `.env.*`: secrets never enter history.
- `data/*` ignores everything *inside* `data/` (the owner's progress database and backups), and
  `!data/.gitkeep` re-includes one empty placeholder file so the folder exists in a fresh clone. This works
  because `data/*` excludes the folder's contents, not the folder itself; the gitignore docs say you can't
  re-include a file if its parent directory is excluded.
- `node_modules/` and `frontend/dist/`: downloaded or built files that can be recreated, so they don't belong
  in history.

## Practice
1. You edited `notes.txt`, ran `git add notes.txt`, then realised it isn't ready. Which command unstages it
   but keeps your edits?
2. A commit pushed yesterday broke the build, and a teammate has already pulled it. Revert or amend?
3. You add `secrets.json` to `.gitignore`, but it was committed last week. Is it now safe?
4. In `.gitignore`, what does `logs/` match that `logs` doesn't, or the other way round?
5. Write a Conventional Commit first line for adding a dark-mode toggle to the Settings page.
6. What does `git switch -c try-grid` do?

*Answers:* 1. `git restore --staged notes.txt` · 2. revert (`git revert <id>`): it adds an undo commit instead of rewriting shared history · 3. no: gitignore doesn't affect tracked files and history still holds it; run `git rm --cached secrets.json`, commit, and rotate the secret · 4. `logs/` matches only a directory named logs; `logs` matches a file or a directory · 5. e.g. `feat(web): dark-mode toggle on the Settings page` · 6. creates a new branch called try-grid at the current commit and switches to it.

## Apply it
Make a practice repo and break things on purpose:

```bash
mkdir ~/git-lab && cd ~/git-lab && git init
echo "eggs" > shopping.txt && git add shopping.txt && git commit -m "feat: shopping list"
echo "milk" >> shopping.txt && git commit -am "feat: add milk"
echo "PASSWORD=hunter2" > .env && echo ".env" > .gitignore
git status                      # .env should NOT appear as untracked
git revert HEAD                 # undo "add milk" with a new commit
git log --oneline               # three commits: the revert is history, not erasure
git switch -c experiment && echo "flour" >> shopping.txt && git commit -am "feat: flour"
git switch main && cat shopping.txt   # no flour on main
git reflog | head               # every move you just made
```

Then run `git log --oneline --graph --all` in `~/Projects/kindling` and pick three commits whose messages
you can explain in your own words. (Read only: don't commit in Kindling.)

## Bridges
Git's "never erase, post a correction" rule is the same as double-entry bookkeeping (fin.accounting_basics),
and NixOS configs kept in Git (linux.nix_basics) give you a rollback-able history of your whole system.
For security, leaked secrets in Git history are a classic finding in sec.appsec_owasp and sec.vuln_mgmt work.

## Summary
- A change moves from the working tree, to staging (`git add`), to history (`git commit`).
- A branch is a movable name for a commit; branch to experiment, merge when it works.
- `.gitignore` keeps secrets and build output out, but doesn't touch files already tracked: rotate leaked secrets.
- Undo gently: `restore` for local edits, `revert` for shared commits, `reflog` to find lost work.
- Conventional Commits (`feat:`, `fix:`, `docs:`) make history readable like a ticket log.
