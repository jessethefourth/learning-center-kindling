---
id: lesson.linux_cli_basics.part2
topic: linux.cli_basics
part: 2
title: "Managing files, links, processes and the environment"
est_minutes: 35
sources:
  - https://www.gnu.org/software/coreutils/manual/coreutils.html
  - https://man7.org/linux/man-pages/man7/signal.7.html
  - https://man7.org/linux/man-pages/man7/inode.7.html
  - https://www.gnu.org/software/bash/manual/bash.html
---

## Learn
Part 1 was about looking. This part is about changing things safely: moving files, understanding links (NixOS is
built out of them), and controlling the programs that are running.

### Files: copy, move, delete, without surprises
| Task | Command | Watch out for |
| --- | --- | --- |
| Make nested folders | `mkdir -p a/b/c` | Without `-p` it fails if `a/b` doesn't exist |
| Copy a folder | `cp -r src/ dest/` | `cp -a` also keeps timestamps and permissions (good for backups) |
| Move or rename | `mv old new` | Silently overwrites `new` if it exists; `mv -i` asks first |
| Delete | `rm file`, `rm -r folder` | No recycle bin. Run the same glob with `ls` first to see what it matches |
| Disk use of a folder | `du -sh folder` | `df -h` shows free space per filesystem instead |

### Links: two kinds of shortcut
Every file's real data is tracked by an **inode** (the filesystem's record of where the bytes are and who owns them).
A file name is just a label pointing at an inode.
- **Hard link** (`ln target name`): a second label on the *same* inode. Delete either name and the data survives
  until the last name is gone. Can't cross filesystems or point at folders.
- **Symbolic link / symlink** (`ln -s target name`): a tiny file that holds a *path*. If the target moves, the
  symlink breaks ("dangling"). Works across filesystems and for folders.

NixOS is symlinks all the way down: `/run/current-system` points to a store path, `/etc/hosts` points into
`/etc/static`, and `ls -l /nix/var/nix/profiles/` shows `system -> system-35-link -> /nix/store/...-nixos-system-...`.
That chain is how rollback works: switching generations just repoints a symlink. (`nix-store --optimise`, which
your `auto-optimise-store = true` setting runs automatically, saves space with *hard* links between identical files.)

### Processes
A **process** is a running program with a number (**PID**) and a parent (**PPID**).
| Task | Command |
| --- | --- |
| Snapshot of everything | `ps aux`, or `ps -eo pid,ppid,user,stat,comm --sort=-%mem \| head` |
| Live view | `top`, or `btop` (installed on your machine) |
| Find by name | `pgrep -a firefox` |
| Ask a program to stop | `kill PID` (sends SIGTERM) or `pkill name` |
| Force it | `kill -9 PID` (SIGKILL), last resort |
| What's listening on a port? | `ss -tulpn` (you'll meet this again in networking) |

**Signals** are short messages the kernel delivers to a process:
| Signal | Number | Sent by | Can the program catch it? |
| --- | --- | --- | --- |
| SIGHUP | 1 | Closing the terminal; many daemons treat it as "reload config" | Yes |
| SIGINT | 2 | **Ctrl-C** | Yes |
| SIGKILL | 9 | `kill -9` | **No**: the kernel ends it, no cleanup |
| SIGTERM | 15 | `kill` with no option (the default) | Yes: the polite "please save and exit" |
| SIGTSTP | 20 | **Ctrl-Z** (pause) | Yes |

Always try SIGTERM first. SIGKILL gives the program no chance to flush files, so a database killed mid-write
(like Kindling's SQLite file) may need recovery.

### Jobs: running things in the background
`make api &` starts a job in the background. **Ctrl-Z** pauses the foreground job, `bg` resumes it in the
background, `fg` brings it back, `jobs` lists them. Background jobs die with the terminal unless you start them
with `nohup` or (better, for anything long-lived) make them a systemd service.

### Exit codes and chaining
Every command ends with an **exit code**: `0` means success, anything else means failure. `echo $?` shows the last one.
- `a && b` runs `b` only if `a` succeeded (`make lint && make test`).
- `a || b` runs `b` only if `a` failed (`ping -c1 host || echo "down"`).
- `a ; b` runs `b` regardless.

### Environment variables and PATH
Variables like `HOME`, `USER` and `PATH` are passed from a process to its children. `PATH` is the ordered list
of folders the shell searches for commands, so the first match wins. `export NAME=value` sets one for the
current shell and everything it starts; `NAME=value cmd` sets it for just that one command. Kindling's
`flake.nix` uses exactly this idea: inside `nix develop` it sets `UV_PYTHON_DOWNLOADS = "never"` so `uv` won't
download its own Python.

**Analogy (kitchen):** SIGTERM is the chef calling "last orders, finish your plates". SIGKILL is pulling the gas
off mid-service: everything stops, and half-cooked plates (unsaved data) go in the bin.

## Example: a stuck dev server
`make web` won't start: "port 5173 already in use".

```bash
ss -tlpn | grep 5173          # who is listening? shows users:(("node",pid=48210,...))
ps -o pid,ppid,etime,cmd -p 48210   # what is it, and how long has it run (etime)?
kill 48210                    # polite SIGTERM first
sleep 2; pgrep -a node        # is it gone?
kill -9 48210                 # only if it ignored SIGTERM
make web
```

The PID here is illustrative; yours will differ. The pattern is what matters: **identify, inspect, ask, verify,
force only if needed.** It's the same order you'd follow in IT support before pulling a power cord.

## Practice
1. You run `rm -r build/ *` instead of `rm -r build/*`. What did the extra space do?
2. You create `ln -s ~/notes.txt link.txt`, then rename `notes.txt` to `notes.md`. What happens to `link.txt`? Would a hard link have survived?
3. Which signal does plain `kill 1234` send, and why is it preferred to `kill -9`?
4. `make lint && make test` prints lint errors. Does `make test` run?
5. You press Ctrl-Z on a running `python3 -m http.server`. Is the server still serving pages? How do you let it continue in the background?
6. `which python3` shows `/etc/profiles/per-user/you/bin/python3` normally, but a different `/nix/store/...` path inside `nix develop`. Why?

*Answers:* 1) `*` became a separate argument, so it deleted everything in the current folder too · 2) the symlink dangles (points at a missing path); a hard link would still work because it points at the inode, not the name · 3) SIGTERM (15); the program can clean up and save before exiting · 4) no: lint failed (non-zero exit), so `&&` stops · 5) no, it's paused (SIGTSTP); type `bg` · 6) `nix develop` puts the dev shell's packages at the front of `PATH`, so its Python is found first.

## Apply it
In a scratch folder, build and break links on purpose:
```bash
mkdir -p ~/scratch/links && cd ~/scratch/links
echo hello > original.txt
ln original.txt hard.txt; ln -s original.txt soft.txt
ls -li          # -i shows inode numbers: which two match?
rm original.txt; cat hard.txt; cat soft.txt
```
Then start `sleep 600 &`, find it with `pgrep -a sleep`, stop it with `kill`, and confirm with `jobs`. Finally
run `ls -l /nix/var/nix/profiles/` and identify your current and previous system generations from the symlinks.

## Bridges
Signals, PIDs and background jobs lead straight into **systemd services** (linux.systemd_services), which
supervise long-running processes for you. Exit codes and `&&` are the backbone of **shell scripting**
(linux.shell_scripting), and spotting odd processes and listeners with `ps` and `ss` is first-response work in
**incident response** (sec.incident_response).

## Summary
- `mkdir -p`, `cp -a`, `mv -i` and a dry run with `ls` before `rm` prevent most file accidents.
- Hard links share an inode; symlinks store a path and can dangle. NixOS generations and rollback are symlink swaps.
- Find a process with `pgrep`/`ps`/`ss`, stop it with SIGTERM first, SIGKILL (9) only as a last resort.
- Exit code 0 means success; `&&` and `||` chain commands on success or failure.
- `PATH` order decides which program runs; dev shells work by putting their tools first.
