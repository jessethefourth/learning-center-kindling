---
id: lesson.linux_shell_scripting.part3
topic: linux.shell_scripting
part: 3
title: "Automation: pipelines, real admin scripts and scheduling (cron, timers, NixOS)"
est_minutes: 40
sources:
  - https://www.gnu.org/software/bash/manual/bash.html
  - https://man7.org/linux/man-pages/man5/crontab.5.html
  - https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html
  - https://www.freedesktop.org/software/systemd/man/latest/systemd.time.html
  - https://search.nixos.org/options?query=systemd.services.%3Cname%3E.startAt
  - https://nixos.org/manual/nixpkgs/stable/
  - https://github.com/NixOS/nixpkgs/blob/master/pkgs/build-support/trivial-builders/default.nix
---

## Learn
You can now write a script that decides and repeats. This part turns that into **automation**: scripts
that chew through text (logs, lists) and run on a schedule with nobody watching.

### 1. Pipelines: small tools, joined
The pipe `|` sends one command's output into the next command's input. Each tool does one small job:

| Tool | Job | Example |
| --- | --- | --- |
| `grep` | Keep lines that match | `grep -i "failed"` |
| `cut` | Pick fields by a delimiter | `cut -d: -f1 /etc/passwd` (usernames) |
| `awk` | Pick whitespace-separated fields (and much more) | `awk '{print $5}'` (5th field) |
| `sed` | Edit text in the stream | `sed 's/old/new/'` |
| `sort` / `uniq -c` | Sort; count identical neighbouring lines | `sort \| uniq -c \| sort -rn` |
| `head` / `tail` / `wc -l` | First / last lines; count lines | `head -5` |

`sort | uniq -c | sort -rn | head` is the classic "top talkers" pattern: sort so duplicates sit
together, count them, sort by count (numeric, reversed), keep the top few. You'll use it on logs,
IP addresses and usernames for the rest of your security career.

**Analogy (kitchen):** a pipeline is the line itself. Prep washes, the next station chops, the next
portions, and nobody needs to know what the others do as long as the hand-off is clean text.

### 2. Output, errors and logs
- `>` writes a file (overwrites), `>>` appends.
- Programs have two output streams: **stdout** (normal output, stream 1) and **stderr** (errors,
  stream 2). `2>/dev/null` hides errors; `>file 2>&1` sends both to one file.
- Write your own errors to stderr: `echo "error: no such dir" >&2`.
- `logger -t myscript "message"` writes to the system journal, so `journalctl -t myscript` finds it later.
  When a script runs as a systemd service, everything it prints lands in the journal automatically.

### 3. Scheduling: cron vs systemd timers
**cron** is the classic scheduler. A crontab line has five time fields, then the command:
```text
# min hour day-of-month month day-of-week  command
  30  2    *            *     *            /home/me/scripts/report.sh
  0   9    *            *     1-5          /home/me/scripts/weekday.sh
```
(`*` = every; the first runs at 02:30 daily, the second at 09:00 Monday to Friday.) Edit yours with
`crontab -e`.

**systemd timers** do the same job with more help: output goes to the journal, `systemctl list-timers`
shows the next run, `Persistent=true` catches up on runs missed while the machine was off, and
`systemd-analyze calendar` checks the schedule before you trust it.

### 4. The NixOS way
On NixOS, `services.cron.enable` defaults to **false**, so `crontab -e` does nothing useful until you turn
cron on. The idiomatic route is a systemd service with `startAt`, which writes the timer for you. To turn
a script into a proper command, nixpkgs has **`writeShellApplication`**: it puts the listed packages on
the script's PATH, adds `set -o errexit -o nounset -o pipefail` (the long names of `set -euo pipefail`)
for you, and runs ShellCheck when it builds, so a script with warnings fails the rebuild.

```nix
let
  topWarnings = pkgs.writeShellApplication {
    name = "top-warnings";
    runtimeInputs = [ pkgs.gawk pkgs.gnused pkgs.coreutils pkgs.systemd ];
    text = ''
      journalctl -b -p warning --no-pager -q \
        | awk '{print $5}' | sed 's/\[.*//; s/:$//' \
        | sort | uniq -c | sort -rn | head -5
    '';
  };
in {
  systemd.services.top-warnings = {
    serviceConfig.Type = "oneshot";
    serviceConfig.ExecStart = "${topWarnings}/bin/top-warnings";
    startAt = "Mon..Fri 07:30";
  };
}
```
For jobs that act on your own files, use `systemd.user.services.<name>` (same options, runs as you).

## Example: "which programs complain most?"
The pipeline from the Nix block, one step at a time, on a real NixOS laptop:
```bash
journalctl -b -p warning --no-pager -q      # this boot, warnings and worse, no pager, no header
# Dec 11 23:41:49 nixos kernel: VMSCAPE: SMT on, STIBP is required ...
#  $1  $2    $3     $4    $5
awk '{print $5}'                            # keep field 5: "kernel:" or "waybar[1234]:"
sed 's/\[.*//; s/:$//'                      # strip "[1234]:" or a trailing ":"  -> "waybar"
sort | uniq -c | sort -rn | head -5         # count and rank
```
Output looks like:
```text
    117 dbus-broker-launch
     83 kernel
     29 waybar
      8 NetworkManager
```
Now you know which unit to investigate with `journalctl -u` first. Wrapped in a script with
`set -euo pipefail`, a `log` function and a schedule, that's a daily health report.

## Practice
1. Write the crontab line for 23:15 every Sunday (day-of-week 0).
2. In `cmd >out.txt 2>&1`, where do error messages go?
3. Which pipeline counts how many lines in `auth.log` contain `Failed password`?
4. On a fresh NixOS install you run `crontab -e`, add a job, and it never runs. Most likely why?
5. Name two things a systemd timer gives you that a plain crontab line doesn't.
6. What does `writeShellApplication` do if your script has a ShellCheck warning?

*Answers:* `15 23 * * 0 /path/to/script` · into `out.txt`, together with normal output · `grep "Failed password" auth.log | wc -l` (or `grep -c`) · `services.cron.enable` defaults to false, so no cron daemon is running · any two of: logs in the journal, `list-timers` shows next/last run, `Persistent=true` catch-up, `systemd-analyze calendar` checking, dependencies and conditions · the build fails, so `nixos-rebuild` stops before anything changes.

## Apply it
Finish `tidy-downloads.sh` from part 2:
1. Replace "would move" with a real `mv -n "$f" "$dir/old/"` (create the folder first with `mkdir -p`;
   `-n` refuses to overwrite). Keep a `--dry-run` option: `if [[ "${1:-}" == "--dry-run" ]]` prints only.
2. Print a final count: `moved N files`.
3. Run it with `--dry-run`, check the list, then run it for real.
4. Schedule it the NixOS way: a `systemd.user.services.tidy-downloads` block with `script` (or
   `writeShellApplication`) and `startAt = "weekly";`. Rebuild, then confirm with
   `systemctl --user list-timers` and, after a run, `journalctl --user -u tidy-downloads`.
If you'd rather not touch your config today, schedule it with `systemd-run --user --on-calendar=weekly`
instead: a temporary timer that's gone after a reboot.

## Bridges
The `sort | uniq -c | sort -rn` pattern is how CySA+ analysts triage logs by hand before a SIEM query
exists, and SSH hardening part 2 uses it to find who is knocking on port 22. Scheduled scripts are also
the bread and butter of IT support automation (cleanup, reports, backups), and NixOS's
`writeShellApplication` is the "your own machine as a lab" idea applied to tooling.

## Summary
- Pipes join small tools: `grep`, `cut`, `awk`, `sed`, `sort`, `uniq -c`, `head`, `wc -l`.
- stdout vs stderr: `>`, `>>`, `2>&1`, `>&2`; `logger` and systemd services write to the journal.
- Cron uses five fields (min hour dom month dow); systemd timers add logs, catch-up and checking.
- On NixOS, cron is off by default: use `systemd.services.<name>.startAt` (or the `user` variant).
- `writeShellApplication` adds strict mode, PATH dependencies and a ShellCheck gate at build time.
