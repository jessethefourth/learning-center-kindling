---
id: lesson.linux_shell_scripting.part1
topic: linux.shell_scripting
part: 1
title: "Your first bash script: shebang, variables, quoting and exit codes"
est_minutes: 35
sources:
  - https://www.gnu.org/software/bash/manual/bash.html
---

## Learn
You already type commands at a terminal every day. A **shell script** is just those commands saved in a
file so you can run them again with one word. Nothing more mysterious than that. This first part is
slow on purpose: by the end you'll have a script that takes input, prints a result and tells the caller
whether it worked.

**Analogy (kitchen):** typing commands one by one is cooking a dish from memory. A script is the
written recipe card: same steps, same order, every time, and anyone on the line can follow it.

### 1. The file and the shebang
```bash
#!/usr/bin/env bash
# hello.sh: my first script. Lines starting with # are comments.
echo "Hello from a script"
```
- Line 1 is the **shebang** (`#!`). It tells the kernel which program should read the file. Using
  `/usr/bin/env bash` means "find bash on my PATH", which matters on NixOS: there's no `/bin/bash`
  there, because programs live in `/nix/store`. (`/usr/bin/env` is one of the few fixed paths NixOS
  keeps.)
- **bash** is the *shell*: the program that reads your commands. `sh` is an older, smaller shell
  language; we'll use bash throughout.

To run it, make it executable once, then call it by path:
```bash
chmod +x hello.sh   # you know this from permissions: add the execute bit
./hello.sh          # ./ means "the file in this folder", because . isn't on PATH
```

### 2. Variables
A **variable** is a named box holding text.
```bash
name="Kindling"          # NO spaces around =  (name = "x" is an error)
echo "Hello, $name"      # $ reads the box
echo "Hello, ${name}!"   # braces mark where the name ends
today=$(date +%F)        # $( ... ) runs a command and stores its output
```
The `$( )` form is called **command substitution**. It's how a script captures a command's answer.

### 3. Quoting: the number-one source of bugs
| You write | What bash does |
| --- | --- |
| `"$file"` (double quotes) | Replaces `$file` with its value and keeps it as **one** piece, even if it has spaces |
| `'$file'` (single quotes) | Takes it literally: prints `$file`, no replacement |
| `$file` (no quotes) | Replaces it, then **splits it on spaces** and expands wildcards like `*` |

If `file="My Notes.txt"`, then `rm $file` tries to delete `My` and `Notes.txt`, two files that probably
don't exist (or worse, do). `rm "$file"` deletes the one file you meant. **Rule: always double-quote
variables** unless you have a reason not to.

### 4. Arguments: input from the command line
When you run `./greet.sh Ana Luis`, the words after the name arrive as **positional parameters**:

| Variable | Holds |
| --- | --- |
| `$0` | The script's own name |
| `$1`, `$2`, ... | First, second... argument |
| `$#` | How many arguments there are |
| `"$@"` | All arguments, each kept as its own piece |

### 5. Exit codes: did it work?
Every command finishes with an **exit code** (also called exit status): `0` means success, anything
else (1 to 255) means some kind of failure. `$?` holds the last command's code. A script ends with
`exit 0` or `exit 1` to report its own result.

You can chain on exit codes:
```bash
mkdir -p backup && echo "folder ready"     # && : run the second only if the first succeeded
ping -c1 -W1 192.0.2.1 || echo "no reply"  # || : run the second only if the first failed
```
You've seen this idea in IT support: a ticket isn't "done" until the check passes. Exit codes are how
programs report pass or fail to each other.

## Example: a tiny "who am I on this box" script
```bash
#!/usr/bin/env bash
# whoami-report.sh: print a short report about this machine.
# Usage: ./whoami-report.sh [label]

label="${1:-no label}"        # use $1, or "no label" if no argument was given
host=$(hostname)
kernel=$(uname -r)
uptime_text=$(uptime -p)

echo "Report: $label"
echo "Host:   $host"
echo "Kernel: $kernel"
echo "Up:     $uptime_text"
echo "Args:   $# given"

exit 0
```
Line by line: `${1:-no label}` is a **default value**: if `$1` is empty, use the text after `:-`.
Each `$( )` captures a command's output into a variable. The `echo` lines print it, with every variable
inside double quotes. `exit 0` reports success. Run it as `./whoami-report.sh "lab check"`, then
`echo $?` straight after: it prints `0`.

## Practice
1. What's wrong with `count = 5`?
2. `dir="Old Files"`. Which is safe, `ls $dir` or `ls "$dir"`, and why?
3. What does `echo '$HOME'` print? And `echo "$HOME"`?
4. You run `./copy.sh a.txt b.txt c.txt`. What are `$2` and `$#`?
5. What does `grep -q root /etc/passwd && echo found` print if root is in the file?
6. Why does `#!/bin/bash` fail on NixOS, and what do you write instead?

*Answers:* spaces around `=`; bash tries to run a command called `count` · `ls "$dir"`: unquoted, it splits into `Old` and `Files` · the literal text `$HOME`; your home path, e.g. `/home/you` · `b.txt` and `3` · `found` (grep exits 0 when it matches) · NixOS has no `/bin/bash`; use `#!/usr/bin/env bash`.

## Apply it
Make a folder `~/scripts`, and in it write `hello.sh` that:
1. takes a name as `$1`, defaulting to your username (`${1:-$USER}`);
2. prints `Hello, <name>. Today is <date>.` using `$(date +%A)`;
3. prints how many arguments it got;
4. ends with `exit 0`.
Run it with no argument, with one, and with `"two words"` in quotes. Then deliberately break it (put
spaces around an `=`), run it, and read the error message: learning what bash's errors look like is half
the skill. Finally run `bash -n hello.sh`, which checks the syntax without running anything.

## Bridges
The Makefile and the pre-commit hook in Kindling (`.githooks/pre-commit`) are real shell you can already
half-read; part 2 walks through the hook. In security, attackers' first-stage payloads are very often
short shell scripts, so reading bash fluently is a CySA+ analyst skill, not just an admin one.

## Summary
- A script is commands in a file; the `#!/usr/bin/env bash` shebang picks the interpreter (portable to NixOS).
- `chmod +x` once, then run with `./name.sh`; `bash -n` checks syntax.
- Variables: `name=value` with no spaces; read with `"$name"`; capture output with `$(command)`.
- Always double-quote variables; single quotes are literal.
- Exit code 0 = success, non-zero = failure; `&&` and `||` act on it; `$1`, `$#`, `"$@"` hold arguments.
