---
id: lesson.linux_cli_basics.part1
topic: linux.cli_basics
part: 1
title: "Finding your way: the filesystem, inspecting files and pipes"
est_minutes: 35
sources:
  - https://man7.org/linux/man-pages/man7/hier.7.html
  - https://www.gnu.org/software/bash/manual/bash.html
  - https://www.gnu.org/software/coreutils/manual/coreutils.html
---

## Learn
You already live in a terminal on NixOS, so this part is less "what is `ls`" and more about the habits that
separate someone who *uses* the shell from someone who can *investigate* with it: knowing where things live,
reading files without opening an editor, and chaining small tools together.

### Where things live (and where NixOS differs)
Most distributions follow the traditional layout described in `man hier`. NixOS keeps the parts the kernel
and users need, but moves the software itself into the Nix store.

| Path | Traditional distro | On your NixOS machine |
| --- | --- | --- |
| `/etc` | System configuration files, edited by hand | Mostly **symlinks** into `/etc/static`, generated from your configuration. Editing them by hand is pointless: the next rebuild replaces them. |
| `/usr/bin`, `/bin` | Hundreds of programs | Almost empty: just `/usr/bin/env` and `/bin/sh`, kept so old scripts with `#!/usr/bin/env` still work. |
| `/nix/store` | Doesn't exist | Every package, each in its own folder named by a hash, read-only. |
| `/run/current-system/sw/bin` | Doesn't exist | Where your system-wide commands (from `environment.systemPackages`) actually appear. |
| `/etc/profiles/per-user/<you>/bin` | Doesn't exist | Your Home Manager packages (because `useUserPackages = true` in your flake). |
| `/home`, `/tmp`, `/var`, `/proc` | Same | Same. `/var/log` exists, but most logs are in the systemd journal. |

**Absolute vs relative paths:** `/etc/hosts` starts at the root, so it works from anywhere. `kb/lessons` is
relative to wherever you are now (`pwd` tells you). `~` is your home folder, `.` is "here", `..` is "one up".

### Asking the system questions
| Question | Command |
| --- | --- |
| What's in this folder, including hidden files, with details? | `ls -la` (or `eza -la`, which you have installed) |
| Where does this command come from? | `type ls` or `which ls`; add `readlink -f "$(which ls)"` to follow the symlink to the store |
| What kind of file is this? | `file somefile` |
| Size, permissions, timestamps | `stat somefile` |
| How do I use this command? | `man ls`, `ls --help`, or `tldr ls` if installed |
| Show a long file one screen at a time | `less file` (`/word` searches, `q` quits) |
| Just the start or end of a file | `head -n 20 file`, `tail -n 20 file`, `tail -f file` to follow it live |
| Which files contain a word? | `grep -rn "word" folder/` (`-i` ignore case, `-l` file names only) |
| Find files by name, age or size | `find ~/Projects -name '*.yaml' -mtime -1` (changed in the last day) |

### Streams, redirection and pipes
Every program gets three channels: **stdin** (input, number 0), **stdout** (normal output, 1) and **stderr**
(errors, 2). The shell lets you rewire them before the program even starts.

| Syntax | Meaning |
| --- | --- |
| `cmd > file` | Send stdout to a file, **overwriting** it |
| `cmd >> file` | Append stdout to a file |
| `cmd 2> errors.txt` | Send only stderr to a file |
| `cmd > all.txt 2>&1` | Send stdout to the file, then point stderr at the same place |
| `cmd 2>/dev/null` | Throw errors away |
| `cmd1 \| cmd2` | stdout of `cmd1` becomes stdin of `cmd2` |

Order matters in `> all.txt 2>&1`: the shell reads left to right, so stdout is redirected first and stderr then
copies it. Written the other way round (`2>&1 > all.txt`), errors still go to the screen.

### Globs and quoting
The **shell** expands wildcards (globs) before the command runs: `*.md` becomes a list of matching names,
`?` matches one character, `{a,b}` expands to both. That's why `find . -name '*.md'` needs quotes: you want
`find` to see the pattern, not the shell's expansion of it.
- Double quotes `"..."` keep spaces together but still expand `$VARIABLES`.
- Single quotes `'...'` keep everything literal.

**Analogy (IT support):** a pipeline is a ticket passing through tiers. Tier 1 (`grep`) filters the noise,
tier 2 (`sort`) organizes it, tier 3 (`uniq -c`) counts duplicates, and the manager (`head`) only reads the top
five. Each tier does one job well and hands its output to the next.

## Example: which Nix store paths does my shell use most?
You want to see which store packages your `PATH` commands come from.

```bash
# 1. List every directory in PATH, one per line
echo "$PATH" | tr ':' '\n'

# 2. Resolve every command in the system profile to its real store path,
#    keep just the package folder, count and rank them
for f in /run/current-system/sw/bin/*; do readlink -f "$f"; done \
  | cut -d/ -f4 \
  | sort | uniq -c | sort -rn | head -5
```

Reading it step by step:
1. `tr ':' '\n'` swaps the colons in `PATH` for newlines, so you can see the search order (the first match wins).
2. `readlink -f` follows each symlink in `/run/current-system/sw/bin` to its real file in `/nix/store/...`.
3. `cut -d/ -f4` splits on `/` and keeps field 4: for `/nix/store/<hash>-coreutils-full-9.12/bin/ls` that is the
   `<hash>-coreutils-full-9.12` part (field 1 is the empty text before the first `/`).
4. `sort | uniq -c` counts identical lines (`uniq` only merges *adjacent* duplicates, hence the sort first);
   `sort -rn` ranks numerically, biggest first; `head -5` keeps the top five.

You'll likely see packages such as util-linux and coreutils near the top, because one package supplies dozens
of commands (coreutils alone gives you `ls`, `cp`, `cat`, `chmod` and many more).

## Practice
1. You're in `~/Projects/kindling/backend`. Write the relative path to `~/Projects/kindling/kb/topics`.
2. What's the difference between `ls > out.txt` and `ls >> out.txt`?
3. A command prints a wall of "Permission denied" errors mixed with useful results. How do you hide only the errors?
4. Why does `find . -name *.md` sometimes fail with "paths must precede expression", while `find . -name '*.md'` works?
5. Write a pipeline that shows how many lines of `/etc/passwd` contain `nologin`.
6. You edit `/etc/hosts` by hand on NixOS (with sudo). What happens at the next `nixos-rebuild switch`, and where should the change go instead?

*Answers:* 1) `../kb/topics` · 2) `>` overwrites the file, `>>` appends to it · 3) add `2>/dev/null` · 4) without quotes the shell expands `*.md` into several file names before `find` sees them; quoting passes the pattern through · 5) `grep nologin /etc/passwd | wc -l` (or `grep -c nologin /etc/passwd`) · 6) it's a symlink into `/etc/static` that the rebuild regenerates, so your edit is lost; put it in your configuration (for example `networking.hosts`) and rebuild.

## Apply it
In `~/Projects/kindling`, answer three questions using only the shell, and save the commands you used in a
scratch file with `>>`:
1. How many lesson files exist? (`ls kb/lessons/*.md | wc -l`)
2. Which lessons mention "NixOS"? (`grep -rl NixOS kb/lessons`)
3. Which five files under `kb/` changed most recently? (`ls -lt kb/**/*` needs `shopt -s globstar`; try
   `find kb -type f -printf '%T@ %p\n' | sort -rn | head -5` instead and work out what each piece does with `man find`.)

## Bridges
Pipelines are the raw material for **shell scripting** (linux.shell_scripting): a script is mostly these same
commands saved in a file. They're also everyday work in security: grepping logs during **incident response**
(sec.incident_response) is this exact skill under time pressure.

## Summary
- NixOS keeps software in `/nix/store`; commands reach you through symlinks in `/run/current-system/sw/bin` and your per-user profile, and most of `/etc` is generated.
- `type`, `file`, `stat`, `man`, `less`, `grep -rn` and `find` answer most "what is this / where is it" questions.
- Three streams: stdin 0, stdout 1, stderr 2. `>` overwrites, `>>` appends, `2>&1` merges errors into wherever stdout points.
- The shell expands globs before the command runs; quote patterns you want the command itself to see.
