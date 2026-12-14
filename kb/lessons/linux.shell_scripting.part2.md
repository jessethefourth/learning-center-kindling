---
id: lesson.linux_shell_scripting.part2
topic: linux.shell_scripting
part: 2
title: "Decisions and repetition: if, tests, loops, functions and safe defaults"
est_minutes: 40
sources:
  - https://www.gnu.org/software/bash/manual/bash.html
  - https://www.shellcheck.net/
---

## Learn
Part 1 scripts ran top to bottom, the same way every time. Real admin tasks need two more powers:
**deciding** (do this only if the file exists) and **repeating** (do this for every file). Add
**functions** to name a chunk of steps and a safety header, and you can read most scripts you'll meet.

**Analogy (kitchen):** `if` is "if the stock is below the line, make more"; a `for` loop is "for every
plate on the pass, wipe the rim"; a function is a sub-recipe ("make the roux") you call by name.

### 1. if: decisions run on exit codes
`if` runs a command and checks its exit code. 0 (success) means "true".
```bash
if grep -q "^$USER:" /etc/passwd; then
  echo "you are a local user"
else
  echo "not in /etc/passwd (maybe a network account)"
fi                        # fi = if backwards: the end of the block
```

### 2. Tests with [[ ]]
`[[ ... ]]` is bash's test command: it exits 0 if the condition is true. Spaces inside the brackets are
required.

| Test | True when |
| --- | --- |
| `[[ -f "$p" ]]` | `$p` is an existing regular file |
| `[[ -d "$p" ]]` | `$p` is an existing directory |
| `[[ -e "$p" ]]` | anything exists at `$p` |
| `[[ -z "$s" ]]` / `[[ -n "$s" ]]` | string is empty / not empty |
| `[[ "$a" == "$b" ]]` / `!=` | strings equal / differ |
| `[[ "$n" -gt 80 ]]` | number greater than (also `-lt`, `-ge`, `-le`, `-eq`, `-ne`) |
| `[[ ! -f "$p" ]]` | `!` flips any test |

Watch the trap: `==` compares **text**, `-eq`/`-gt` compare **numbers**. For arithmetic itself, bash has
`(( ))`: `(( count > 3 ))` or `total=$(( a + b ))`.

You'll also see single brackets `[ ... ]` (the older, portable `test` command). It works much the same,
but is stricter about quoting; prefer `[[ ]]` in bash scripts.

### 3. for loops: once per item
```bash
for f in ~/Downloads/*.pdf; do
  echo "PDF: $f"
done
```
The loop variable `f` takes each value in turn. Lists can be words (`for host in web db mail`), a
wildcard, or `"$@"` (every script argument). One gotcha: if no file matches `*.pdf`, bash hands you the
literal text `*.pdf`, so check with `[[ -e "$f" ]] || continue` inside the loop (`continue` skips to
the next item; `break` leaves the loop).

### 4. while read: once per line
```bash
while read -r line; do
  echo "got: $line"
done < servers.txt          # feed the file into the loop
```
`read -r` reads one line into `line` (the `-r` stops backslashes being treated as escapes). This is how
you process a list of hostnames, users or IPs one per line.

### 5. Functions
```bash
log() {
  echo "[$(date +%T)] $*"     # $* = all the function's arguments joined into one string
}
log "starting backup"
```
Inside a function, `$1`, `$2` are the *function's* arguments, not the script's. Use `local name=...`
for variables that should stay inside it.

### 6. The safety header: set -euo pipefail
| Option | Effect |
| --- | --- |
| `set -e` | Stop the script when a command fails (instead of carrying on blindly) |
| `set -u` | Treat an unset variable as an error (catches typos like `$fiel`) |
| `set -o pipefail` | A pipeline fails if *any* part fails, not just the last command |

Without these, a failed `cd /backup` followed by `rm -rf *` deletes whatever folder you happened to be
in. With them, the script stops at the failed `cd`. It isn't perfect (commands inside an `if` test or
before `||` are allowed to fail, by design), but it's the right default for admin scripts.

**ShellCheck** (`nix shell nixpkgs#shellcheck`, then `shellcheck myscript.sh`) is a linter for shell: it
points out unquoted variables, typos and the gotchas above, with an explanation page for each warning.

## Example: reading Kindling's pre-commit hook
This is the real file at `.githooks/pre-commit` in the Kindling repo:
```bash
#!/usr/bin/env bash
# Runs `make lint` before every commit. If it fails, the commit stops so you can fix it first.
# (Skip once in an emergency with `git commit --no-verify`.)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
if command -v uv >/dev/null && command -v npm >/dev/null; then
  make lint
else
  # Not inside `nix develop`: borrow the dev shell just for this check.
  nix develop --command make lint
fi
```
- `set -euo pipefail`: stop on the first failure, so a failed lint exits non-zero, and git sees a
  non-zero exit from a pre-commit hook as "refuse the commit".
- `cd "$(git rev-parse --show-toplevel)"`: command substitution finds the repo's top folder; quoted in
  case the path has spaces.
- `if command -v uv >/dev/null && command -v npm >/dev/null`: `command -v` exits 0 if a program exists.
  `>/dev/null` throws away its printed output; only the exit code matters. Both must succeed (`&&`).
- Otherwise it runs the check inside the Nix dev shell. Exit code of the whole script = exit code of
  `make lint`.

A handful of lines, and every idea from parts 1 and 2 is in it.

## Practice
1. Write the test for "`$dir` is NOT a directory".
2. `a="10"; b="9"`. Is `[[ "$a" > "$b" ]]` true? Is `[[ "$a" -gt "$b" ]]` true?
3. What does `set -u` catch?
4. In a loop over `*.log`, no `.log` files exist. What value does the loop variable get?
5. Inside `greet() { echo "Hi $1"; }`, called as `greet Ana` from a script run as `./s.sh Luis`, what prints?
6. Why does a pre-commit hook need to exit non-zero when lint fails?

*Answers:* `[[ ! -d "$dir" ]]` · no: `>` compares text, and "1" sorts before "9"; yes: `-gt` compares numbers, 10 > 9 · using a variable that was never set (often a typo) · the literal pattern `*.log` · `Hi Ana` (functions get their own `$1`) · git only refuses the commit when the hook's exit code is non-zero.

## Apply it
Write `~/scripts/tidy-downloads.sh`:
1. Start with the shebang and `set -euo pipefail`.
2. Define `log()` as in the lesson.
3. Take a folder as `$1`, defaulting to `~/Downloads`; if it isn't a directory, `log` an error and `exit 1`.
4. Loop over the files in it and, for each one older than 30 days, **only print** `would move: <file>`.
   (Hint: `find "$dir" -maxdepth 1 -type f -mtime +30` gives you the list; feed it to
   `while read -r f`.)
5. Run `shellcheck` on it and fix every warning.
Leave it as a dry run: printing before acting is how admins test destructive scripts. You'll add the real
action and a schedule in part 3.

## Bridges
Every `if` here is a control decision, the same shape as a firewall rule or a SOAR playbook step
("if the alert is from a known-bad IP, then block"). FastAPI and Python scripts use the very same ideas
(if, for, functions) with different spelling, so this lesson pays off twice.

## Summary
- `if` runs a command and branches on its exit code; `[[ ]]` provides file, string and number tests.
- `==` compares text, `-gt`/`-lt`/`-eq` compare numbers; `(( ))` does arithmetic.
- `for x in list` repeats per item; `while read -r line` repeats per line of input.
- Functions name reusable steps and get their own `$1`, `$2`; use `local` inside them.
- Start admin scripts with `set -euo pipefail` and run ShellCheck on them.
