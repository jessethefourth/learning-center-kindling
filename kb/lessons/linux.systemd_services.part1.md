---
id: lesson.linux_systemd_services.part1
topic: linux.systemd_services
part: 1
title: "systemd: units, systemctl, journalctl and the NixOS way"
est_minutes: 40
sources:
  - https://www.freedesktop.org/software/systemd/man/latest/systemctl.html
  - https://www.freedesktop.org/software/systemd/man/latest/journalctl.html
  - https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html
  - https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html
  - https://nixos.org/manual/nixos/stable/
  - https://search.nixos.org/options?query=systemd.services
---

## Learn
You got the systemd question right on the skill check, so this lesson moves quickly through the basics
and spends its time on what trips people up: enabled vs started, reading logs well, timers, and how
NixOS changes the picture.

### Units: everything systemd manages
**systemd** is process 1 (PID 1), the first program the kernel starts. It starts everything else
and supervises it. Each thing it manages is a **unit**, described by a small text file:

| Unit type | Ending | What it is |
| --- | --- | --- |
| Service | `.service` | A program to run: a **daemon** (a background program, e.g. `sshd`) or a one-shot job |
| Timer | `.timer` | A schedule that starts a service (systemd's answer to cron) |
| Target | `.target` | A group of units, a bit like a runlevel (`multi-user.target`, `graphical.target`) |
| Socket, mount, path... | `.socket`, `.mount`, `.path` | Start a service on a connection, mount a disk, watch a file |

A service file has three sections: `[Unit]` (description, ordering such as `After=`, conditions),
`[Service]` (`ExecStart=` the command, `User=`, `Restart=`) and `[Install]` (`WantedBy=`, which target
pulls it in at boot).

### Started vs enabled: two different switches
- **start / stop / restart** change what is running *right now*.
- **enable / disable** change what starts *at boot*. `enable --now` does both.
- **mask** links the unit to `/dev/null` so nothing can start it, not even by hand.

| Command | What it does |
| --- | --- |
| `systemctl status sshd` | State, main PID, and the last few log lines: always look here first |
| `systemctl is-active X` / `is-enabled X` | One-word answers, handy in scripts |
| `systemctl list-units --failed` | Everything that broke |
| `systemctl list-timers` | Every timer, when it last ran and when it runs next |
| `systemctl cat X` | Print the unit file actually in use |
| `systemctl reload X` | Ask the daemon to re-read its config without restarting (if it supports that) |
| `systemctl --user ...` | Your own per-user units instead of system ones |

### journalctl: one searchable log for everything
systemd's **journal** collects output from every unit and the kernel. Filters you'll use daily:

| Filter | Meaning |
| --- | --- |
| `-u sshd` | Only this unit |
| `-b` / `-b -1` | This boot / the previous boot |
| `-p err` | Priority `err` and worse (the levels run emerg, alert, crit, err, warning, notice, info, debug) |
| `--since "1 hour ago"` / `--since today` | Time window |
| `-f` | Follow new lines live, like `tail -f` |
| `-k` | Kernel messages only (what `dmesg` shows) |
| `-e` | Jump to the end |

Filters combine: `journalctl -b -u NetworkManager -p warning` is "this boot, this unit, warnings and worse".

### Timers
A timer unit has `OnCalendar=` (a calendar time such as `daily` or `Mon..Fri 07:30`) and usually
`Persistent=true`, which means "if the machine was off when it was due, run it at next boot". Test a
schedule before trusting it: `systemd-analyze calendar "Mon..Fri 07:30"` prints the next time it fires.

### The NixOS way
On most distros you edit files in `/etc/systemd/system` and run `systemctl enable`. On NixOS those
files are generated from your configuration, and you declare the service instead:

```nix
systemd.services.disk-report = {
  description = "Write a disk usage report";
  wantedBy = [ "multi-user.target" ];   # replaces `systemctl enable`
  path = [ pkgs.coreutils ];            # programs on the service's PATH
  serviceConfig = {
    Type = "oneshot";
    User = "nobody";
  };
  script = ''
    df -h > /tmp/disk-report.txt
  '';
  startAt = "daily";                    # NixOS writes a matching .timer for you
};
```

| Classic distro | NixOS |
| --- | --- |
| Write `/etc/systemd/system/foo.service` | `systemd.services.foo = { ... };` |
| `systemctl enable foo` | `wantedBy = [ "multi-user.target" ];` |
| Write `foo.timer` with `OnCalendar=` | `startAt = "daily";` (or `systemd.timers.foo`) |
| `systemctl daemon-reload` after editing | `nixos-rebuild switch` does it |
| `systemctl disable --now foo` | Delete the block (or `enable = false` for a module) and rebuild |

The NixOS manual explains why `wantedBy` replaces `[Install]`: enabling is a *stateful* change made by
hand, and NixOS wants the configuration to be the single source of truth. `start`, `stop`, `restart`,
`status` and `journalctl` all work exactly as usual; they just don't survive a rebuild or reboot if they
contradict the config.

**Analogy (kitchen):** the unit file is the station's prep card, `enable` is putting the station on
tomorrow's opening checklist, `start` is firing it up now, and the journal is the expo printer roll
that records every ticket. On NixOS the opening checklist is printed by head office (your config): you
can still light a burner by hand today, but tomorrow's checklist won't know about it.

## Example: reading your own backup service
Your NixOS config defines a restic backup (`services.restic.backups.home`), and NixOS turned it into a
service plus a timer. Inspect it the same way you'd inspect any unit:

```bash
systemctl list-timers restic-backups-home.timer   # next and last run
systemctl status restic-backups-home.service      # did the last run succeed?
systemctl cat restic-backups-home.service         # the generated unit file
journalctl -u restic-backups-home.service --since "2 days ago"
```

In `systemctl cat` you'll find the line your config added through
`systemd.services.restic-backups-home.unitConfig.ConditionPathIsMountPoint`: a `[Unit]` **condition**.
If the backup drive isn't mounted, systemd skips the run quietly instead of marking the unit failed,
and `systemctl status` says the condition wasn't met. That one line is the difference between "a red
failed unit every night the drive is unplugged" and "a clean skip".

## Practice
1. You ran `systemctl start foo` and rebooted. foo isn't running. Why?
2. Which command shows only error-level and worse messages from the previous boot?
3. What does `Persistent=true` add to a timer?
4. On NixOS, what option replaces `systemctl enable foo`?
5. Which `systemctl` command stops a unit being started even manually?
6. With `networking.firewall.logRefusedConnections = true;`, where do the NixOS firewall's refused-connection messages go?

*Answers:* start only affects now; it was never enabled (on NixOS, it has no `wantedBy`) · `journalctl -b -1 -p err` · it runs a missed job at the next boot if the machine was off when it was due · `wantedBy = [ "multi-user.target" ];` · `systemctl mask` · the kernel log: `journalctl -k` (or `dmesg`).

## Apply it
On your machine, in 20 minutes:
1. `systemctl list-units --failed` and `systemctl --user list-units --failed`. Note anything failed and
   run `systemctl status` on it.
2. `systemctl list-timers`. For each timer, say in one sentence what its service does (`systemctl cat`
   helps).
3. `journalctl -b -p warning --no-pager | less`. Pick the noisiest unit and decide: real problem or
   harmless chatter?
4. Run `systemd-analyze calendar "Mon..Fri 07:30"` and then a schedule of your own choosing.
Write the findings into a note; you'll reuse the timer knowledge in shell scripting part 3.

## Bridges
Incident response (Security+, CySA+) starts with logs, and `journalctl` filters by unit, time and
priority are exactly the skill a SOC analyst uses in a SIEM. SSH hardening builds on this lesson:
you'll restart `sshd` and read its journal to confirm a change took effect, and NixOS's declarative
services are the "your own machine as a lab" bridge to attack surface work.

## Summary
- systemd (PID 1) manages units: services, timers, targets, sockets and more.
- `start`/`stop` change now; `enable`/`disable` change boot; `mask` blocks starting entirely.
- `journalctl -u <unit> -b -p err --since ...` filters the journal; `-k` is the kernel log.
- Timers use `OnCalendar=` and `Persistent=true`; check schedules with `systemd-analyze calendar`.
- On NixOS, declare `systemd.services.<name>` with `wantedBy` and `startAt`, then `nixos-rebuild switch`.
