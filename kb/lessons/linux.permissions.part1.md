---
id: lesson.linux_permissions.part1
topic: linux.permissions
part: 1
title: "Users, groups and permissions: who can do what, and least privilege"
est_minutes: 40
sources:
  - https://man7.org/linux/man-pages/man1/chmod.1.html
  - https://man7.org/linux/man-pages/man2/umask.2.html
  - https://man7.org/linux/man-pages/man7/inode.7.html
  - https://nixos.org/manual/nixos/stable/#sec-user-management
  - https://wiki.nixos.org/wiki/Sudo
---

## Learn
Linux answers one question millions of times a second: **may this user do this to this file?** Every file
and folder records an owner, a group and three sets of permission bits. Get these right and a compromised
program can only damage what its user could reach. That idea is **least privilege**: give each account
exactly the access its job needs, nothing more.

### Users and groups
- Every account has a numeric **UID**; the name is just a label. `root` is UID 0 and bypasses permission checks.
- Every account has a primary group and can belong to more. `id` shows yours. On your machine that includes
  `wheel` (may use sudo), `networkmanager`, `video`, `libvirtd` and `kvm`.
- Accounts live in `/etc/passwd` (readable by everyone, no passwords in it); password hashes are in
  `/etc/shadow` (readable only by root and the `shadow` group).
- System services usually run as their own unprivileged users (for example `nobody`, or a per-service user),
  with a shell like `nologin` so nobody can log in as them.

**On NixOS** you declare accounts in configuration instead of running `useradd`:
```nix
users.users.e4ght = {
  isNormalUser = true;
  extraGroups = [ "networkmanager" "wheel" "video" ];
};
```
Adding a group here and rebuilding changes `/etc/group`, but your running session keeps its old group list:
log out and back in (or run `newgrp groupname` in one shell) before it takes effect. With
`users.mutableUsers = false`, the accounts on the machine exactly match the configuration and `useradd` is no
longer available.

### Reading permissions
`ls -l` shows something like `-rw-r----- 1 root shadow 1161 ... /etc/shadow`:

```
-  rw-  r--  ---
|   |    |    └─ other: everyone else
|   |    └────── group (shadow): read
|   └─────────── user/owner (root): read, write
└─────────────── type: - file, d directory, l symlink
```

What `r`, `w` and `x` mean depends on whether it's a file or a folder:
| Bit | On a file | On a directory |
| --- | --- | --- |
| `r` (4) | Read the contents | **List** the names inside |
| `w` (2) | Change the contents | Create, delete or rename entries inside (even files you don't own!) |
| `x` (1) | Run it as a program | **Enter** it and reach files inside (traverse) |

Two consequences people miss: a folder with `r` but no `x` lets you see file names but not open them, and
deleting a file needs `w` on the *folder*, not on the file.

### Octal and chmod
Add the numbers per group: `rwx` = 4+2+1 = 7, `rw-` = 6, `r-x` = 5, `r--` = 4.
| Octal | Letters | Typical use |
| --- | --- | --- |
| 755 | `rwxr-xr-x` | Programs, normal folders |
| 644 | `rw-r--r--` | Normal files (Kindling's `Makefile`) |
| 700 | `rwx------` | Private folders (Kindling's `data/`, your home folder) |
| 600 | `rw-------` | Secrets: SSH keys, Kindling's `kindling.sqlite`, a backup password file |
| 640 | `rw-r-----` | Owner writes, a group reads (`/etc/shadow` uses this idea) |

```bash
chmod 600 secret.txt        # octal: set exactly
chmod u+x script.sh         # symbolic: add execute for the owner
chmod go-rwx private/       # remove everything from group and other
chmod -R g+rX shared/       # capital X: execute only on folders (and files already executable)
chown alice:devs file       # change owner and group (owner change needs root)
```

### umask: the default for new files
New files start from 666 and folders from 777, minus the **umask**. Your shell's umask is `022`, giving
files 644 and folders 755. Kindling's `make db-reset` runs `umask 077` first, so its backups are born 600: there
is never a moment when another user could read them. `backend/app/db/session.py` does the same for the database
(it creates `data/` as 700 and the database as 600 and tightens them if they've loosened).

### Special bits
| Bit | Octal | Shows as | Effect |
| --- | --- | --- | --- |
| setuid | 4000 | `s` in owner's `x` | The program runs as the **file's owner** (usually root) |
| setgid | 2000 | `s` in group's `x` | Program runs as the file's group; on a folder, new files inherit the folder's group (handy for shared folders) |
| sticky | 1000 | `t` in other's `x` | In a folder, only a file's owner can delete it. `/tmp` is `1777` (`drwxrwxrwt`). |

setuid root programs are a favourite privilege-escalation target, so attackers hunt them with
`find / -perm -4000 2>/dev/null`. **NixOS twist:** the Nix store is read-only and can't hold setuid files, so
NixOS builds small setuid wrappers in `/run/wrappers/bin` (`sudo`, `passwd`, `su`, `mount` and a few others).
`stat -c '%a %A' /run/wrappers/bin/sudo` shows `4511 -r-s--x--x`.

### sudo and wheel
`sudo` runs one command as root after checking that you're allowed (on NixOS, by default, members of `wheel`).
It beats logging in as root because each command is deliberate and logged. Use `sudoedit` (or `sudo -e`) to edit
a root-owned file with your own editor running as you, rather than running the whole editor as root. On NixOS
most root-owned config is generated, so day to day you mostly need sudo for `nixos-rebuild`.

**Analogy (banking):** the vault (`/etc/shadow`) is readable only by the branch manager (root) and the audit team
(the `shadow` group). Tellers (normal users) have badges for the lobby and their own drawer (`700` home folders).
`sudo` is the dual-control procedure: a teller can open the vault for one specific task, it's logged, and the
door shuts again afterwards. A setuid program is a night-deposit slot: anyone can use it, and it acts with the
bank's authority, which is exactly why it must be built very carefully.

## Example: sharing a folder with a lab VM group safely
You want a `~/lab-share` folder that you and members of `libvirtd` can write to, but nobody else can read.

```bash
mkdir ~/lab-share
chgrp libvirtd ~/lab-share     # you can set a group you belong to
chmod 2770 ~/lab-share         # rwx for you and the group, nothing for other, setgid
ls -ld ~/lab-share             # drwxrws--- ... e4ght libvirtd ... lab-share
```

Why each digit: `2` (setgid) makes new files inherit the `libvirtd` group, so teammates can keep working on them;
`7` gives you full access; the second `7` gives the group the same; `0` shuts everyone else out. One snag: your
home folder is `700`, so the group can't *reach* `~/lab-share` at all (no `x` on the parent). A real shared
folder belongs outside your home, for example under `/srv`. Permission problems are often on a parent folder.

## Practice
1. Convert `rwxr-x---` to octal, and `640` to letters.
2. A file is `-rw-rw-rw-` in a folder that is `drwxr-xr-x` owned by root. Can another normal user change the file's contents? Can they delete it?
3. Your umask is `027`. What permissions does a new file get? A new folder?
4. Why is `chmod -R 777` a bad fix for "permission denied", and what should you check first?
5. You add `"docker"` to `extraGroups`, rebuild, and `docker ps` still says permission denied. Why?
6. What does the `t` in `/tmp`'s `drwxrwxrwt` stop?

*Answers:* 1) 750; `rw-r-----` · 2) yes, the file is world-writable; no, deleting needs `w` on the folder, which only root has · 3) files 640 (666 minus 027), folders 750 · 4) it gives every user (and every compromised service) write access to everything below, and loses the original modes; check owner, group, the modes with `ls -l`, and the parent folders' `x` bits · 5) group changes only apply to new logins; log out and in (or `newgrp docker`) · 6) the sticky bit stops users from deleting or renaming other users' files, even though everyone can write to the folder.

## Apply it
Audit your own machine for 15 minutes:
1. `ls -la ~/.ssh` (if it exists): private keys should be `600` and the folder `700`. Fix anything looser.
2. `stat -c '%a %U:%G %n' ~/Projects/kindling/data ~/Projects/kindling/data/*` and confirm the database files are `600`.
3. `find ~ -xdev -perm -o+w -not -type l 2>/dev/null | head` lists files any user could write; investigate each.
4. `ls -l /run/wrappers/bin` lists every setuid/setgid program NixOS installed. Write down which ones you
   recognize, and for one you don't, find out which NixOS option or package adds it.

## Bridges
Least privilege is the same principle as **identity and access management** (sec.iam) at company scale, and
setuid hunting is a standard step in privilege-escalation checks. Next, **systemd services**
(linux.systemd_services) run each daemon as its own user, and **SSH hardening** (linux.ssh_hardening) depends
on correct key-file modes.

## Summary
- Each file has an owner, a group and `rwx` bits for user, group and other; root (UID 0) bypasses them.
- On folders, `r` lists, `x` enters, `w` creates and deletes. Deleting a file depends on the folder's `w`.
- Octal sums 4/2/1 per group: 755 programs and folders, 644 files, 700/600 private. umask removes bits from new files.
- setuid runs a program as its owner (a privilege-escalation target); NixOS keeps setuid wrappers in `/run/wrappers/bin`.
- On NixOS, declare users and groups in `users.users`; group changes need a new login.
