---
id: lesson.linux_ssh_hardening.part1
topic: linux.ssh_hardening
part: 1
title: "SSH keys and a locked-down sshd (and the NixOS options for it)"
est_minutes: 40
sources:
  - https://man.openbsd.org/sshd_config
  - https://man.openbsd.org/ssh-keygen
  - https://man.openbsd.org/ssh_config
  - https://search.nixos.org/options?query=services.openssh
  - https://nixos.org/manual/nixos/stable/
---

## Learn
SSH (Secure Shell, TCP port 22 by default) gives you an encrypted remote shell. It's the front door of
almost every Linux server, which makes it the first thing attackers try and the first thing you harden.
You already passed the SSH question on the skill check, so this part focuses on *why* each setting
matters and on the exact NixOS options.

### Key pairs instead of passwords
A **key pair** is two linked files:
- the **private key** (`~/.ssh/id_ed25519`) stays on your machine, ideally protected by a passphrase;
- the **public key** (`~/.ssh/id_ed25519.pub`) is copied to each server, into
  `~/.ssh/authorized_keys` of the account you log in as.

At login the server sends a challenge only the private key can sign. The private key never crosses the
network, so there's nothing to phish or brute-force over the wire, and a leaked server can't replay it.

**Analogy (banking):** a password is a PIN you say out loud at the counter; anyone listening (or
guessing) can use it. A key pair is a signature card: the bank keeps a copy of what your signature
looks like (public key) and checks each signed slip, but never holds the pen (private key).

```bash
ssh-keygen -t ed25519 -C "laptop 2026"        # make a key; set a passphrase when asked
ssh-copy-id -i ~/.ssh/id_ed25519.pub me@server # append the public key to the server's authorized_keys
ssh-keygen -lf ~/.ssh/id_ed25519.pub           # show the key's fingerprint
```
`ssh-agent` holds the unlocked key in memory so you type the passphrase once per session. (On NixOS,
`programs.ssh.startAgent = true;` starts it for you.)

Permissions matter: sshd refuses keys if `~/.ssh` or `authorized_keys` can be written by other users.
Use `700` for `~/.ssh` and `600` for `authorized_keys` and private keys.

### Host keys: is this really the server?
Keys work both ways. The *server* has its own host key, and the first time you connect, ssh shows its
fingerprint and asks you to trust it. Your answer is saved in `~/.ssh/known_hosts`. If the fingerprint
later changes, ssh shows a loud `REMOTE HOST IDENTIFICATION HAS CHANGED` warning: either the server was
rebuilt or someone is in the middle. Don't click through it; confirm the new fingerprint out of band.

### The server side: sshd_config
The daemon `sshd` reads `/etc/ssh/sshd_config`. The OpenSSH defaults are friendlier than they are
safe:

| Setting | Upstream default | Hardened | Why |
| --- | --- | --- | --- |
| `PasswordAuthentication` | yes | **no** | No passwords means nothing to brute-force |
| `KbdInteractiveAuthentication` | yes | **no** | Another prompt-based route that can ask for a password |
| `PermitRootLogin` | prohibit-password | **no** | Log in as yourself, then `sudo`: logs show who did what |
| `PubkeyAuthentication` | yes | yes | Keys are the way in |
| `AllowUsers` | (everyone) | `AllowUsers alice` | Only named accounts may log in at all |
| `MaxAuthTries` | 6 | 3 | Fewer guesses per connection |
| `X11Forwarding` | no | no | Leave it off unless you need remote GUI apps |

Changing the port from 22 cuts log noise from bots, but it's not a security control by itself:
scanners find SSH on any port.

### The NixOS way
On NixOS you don't edit `/etc/ssh/sshd_config` (it's generated). The same settings live under
`services.openssh.settings`:

```nix
services.openssh = {
  enable = true;
  # openFirewall defaults to true: enabling sshd also opens its port in the firewall.
  settings = {
    PasswordAuthentication = false;
    KbdInteractiveAuthentication = false;
    PermitRootLogin = "no";
    AllowUsers = [ "alice" ];
  };
};
users.users.alice.openssh.authorizedKeys.keys = [
  "ssh-ed25519 AAAAC3...rest-of-key laptop 2026"
];
```
Note the NixOS module's own defaults: `PasswordAuthentication` and `KbdInteractiveAuthentication` are
`true`, `PermitRootLogin` is `"prohibit-password"`, and `openFirewall` is `true`. So `enable = true`
alone gives you password logins on an open port. Declaring the authorized key in the config has a bonus:
it's version-controlled and rebuilt identically on every machine.

The **client** side is `ssh_config` (`~/.ssh/config`, or `programs.ssh.extraConfig` in your NixOS config):
host aliases, which key to use, `IdentitiesOnly yes` so ssh offers only that key.

### Don't lock yourself out
1. Confirm key login works *before* turning passwords off.
2. Keep one SSH session open while you change and reload sshd; test from a second terminal.
3. Check the config first: `sudo sshd -t` (syntax check, silent when fine), and `sudo sshd -T` to see
   the effective settings.
4. Have console access (VM console, physical keyboard) as the fallback.

## Example: hardening a lab VM
You have a NixOS VM in your lab with password SSH on and want keys only.
1. On the laptop: `ssh-keygen -t ed25519 -C "lab"`, then `ssh-copy-id -i ~/.ssh/id_ed25519.pub alice@vm`.
2. `ssh alice@vm` again: no password prompt (only the key passphrase, once ssh-agent holds it).
3. In the VM's config: paste the public key into `users.users.alice.openssh.authorizedKeys.keys`, set
   the three settings above, `nixos-rebuild switch`, keeping the first session open.
4. From a second terminal: `ssh -o PubkeyAuthentication=no alice@vm` must now fail with
   `Permission denied (publickey)`. That's the proof that passwords are off.
5. `sudo sshd -T | grep -Ei 'passwordauth|kbdinteractive|permitroot'` prints the *effective* settings, so
   you check what sshd actually uses, not what you think you wrote.

## Practice
1. Which file on the server holds the public keys allowed to log in as an account?
2. Why is a passphrase on the private key still worth having?
3. A NixOS host has only `services.openssh.enable = true;`. Can someone try passwords from the network?
4. What does `PermitRootLogin prohibit-password` allow?
5. ssh warns `REMOTE HOST IDENTIFICATION HAS CHANGED`. What are the two possible explanations?
6. Which command shows sshd's effective settings?

*Answers:* `~/.ssh/authorized_keys` (on NixOS, also the file generated from `openssh.authorizedKeys.keys`) · a stolen key file is useless without it · yes: the module defaults to password auth on and `openFirewall = true` · root may log in with a key, but not with a password or keyboard-interactive prompt · the server's host key was regenerated (rebuild, reinstall) or someone is intercepting the connection · `sshd -T` (run as root).

## Apply it
Audit your own SSH setup, read-only, on your laptop:
1. `ls -la ~/.ssh` and check modes (700 on the folder, 600 on private keys).
2. `for k in ~/.ssh/*.pub; do ssh-keygen -lf "$k"; done` lists each key's size, type and comment
   (a loop from shell scripting part 2). Plan to replace any old RSA or DSA key with ed25519, and
   delete any key you can't explain.
3. `ssh-keygen -y -P "" -f ~/.ssh/id_ed25519 >/dev/null 2>&1 && echo "NO passphrase"`: if it prints, add one
   with `ssh-keygen -p -f ~/.ssh/id_ed25519`.
4. `ssh -G github.com | grep -Ei '^(identityfile|identitiesonly|user) '` shows the effective client
   settings, including what your `programs.ssh.extraConfig` adds.
5. `systemctl status sshd`: on a laptop you probably want it not running at all. If it is, decide
   whether you need it.

## Bridges
This is Security+ identity and access management in practice: keys are "something you have", the
passphrase is "something you know", and `AllowUsers` plus no root login is least privilege. It also leans
on Linux permissions (sshd checks file modes) and on systemd (`systemctl status sshd`, `journalctl -u sshd`).

## Summary
- Keys beat passwords: the private key never leaves your machine; protect it with a passphrase and ssh-agent.
- `known_hosts` pins the server's host key; a changed-key warning means verify before connecting.
- Harden sshd: `PasswordAuthentication no`, `KbdInteractiveAuthentication no`, `PermitRootLogin no`, `AllowUsers`.
- NixOS: `services.openssh.settings.*` and `users.users.<name>.openssh.authorizedKeys.keys`; its defaults allow passwords and open the firewall.
- Test with a second session and `sshd -T` before you close the first one.
