---
id: lesson.linux_nix_basics.part1
topic: linux.nix_basics
part: 1
title: "How Nix thinks: the store, generations and the Nix language"
est_minutes: 40
sources:
  - https://nix.dev/manual/nix/stable/store/
  - https://nix.dev/tutorials/nix-language
  - https://nix.dev/manual/nix/stable/package-management/garbage-collection
  - https://nixos.org/manual/nixos/stable/
---

## Learn
You already run NixOS daily and rebuild with `nh os switch`. This part fills in *why* it behaves the way it
does, so that when something breaks you can reason about it instead of pasting fixes from forums.

### Imperative vs declarative
- **Imperative** (most distros): you run a sequence of commands (`apt install`, edit `/etc/ssh/sshd_config`,
  `systemctl enable`). The machine's state is the sum of everything anyone ever did to it, and nobody has the
  full list.
- **Declarative** (NixOS): you write down *what the machine should be* in `configuration.nix` (or your flake),
  and `nixos-rebuild` builds a whole system matching it. The file is the full list.

**Analogy (kitchen):** imperative admin is a cook who adjusts the soup all day ("bit more salt, splash of
stock") until nobody knows what's in it. Declarative is the written recipe card: any cook, any day, gets the
same soup, and if a change ruins it you go back to yesterday's card.

### The Nix store
Every package lives in its own read-only folder:
```
/nix/store/qrazwqb4bpdk7g4ik40wgk671176y8q9-coreutils-full-9.12
           └─────────── hash ──────────────┘ └── name-version ──┘
```
The **hash** is computed from *everything that went into the build*: the source code, the build script, the
compiler and every dependency, each with its own hash. Change any input, even a compile flag, and you get a
different path. Consequences:
- **Many versions side by side.** Two programs can need two different OpenSSL versions; each refers to its own
  exact path, so there's no "dependency hell".
- **Nothing is changed in place.** An upgrade builds new paths next to the old ones, so the old system still exists.
- **Reproducible.** The same inputs give the same path, so a build can be downloaded from the binary cache
  (cache.nixos.org) instead of compiled when someone has already built it.

The recipe for one build is called a **derivation** (a `.drv` file in the store). Building it produces the
output path.

### Generations and rollback
Each `nixos-rebuild switch` creates a new **system generation**: a store path containing the whole system,
plus a numbered symlink in `/nix/var/nix/profiles/` (`system-35-link`). `/run/current-system` points to the
active one.
| Command | Effect |
| --- | --- |
| `sudo nixos-rebuild switch` | Build, activate now, and make it the boot default |
| `sudo nixos-rebuild boot` | Build and make it the boot default, but don't activate until reboot |
| `sudo nixos-rebuild test` | Build and activate now, but **don't** add it to the boot menu (a reboot undoes it) |
| `nixos-rebuild build` | Only build (leaves a `./result` symlink); nothing changes |
| `nixos-rebuild list-generations` | List generations with build date and NixOS version |
| `sudo nixos-rebuild switch --rollback` | Switch back to the previous generation |

The boot menu also lists older generations, which saves you if a change breaks booting. Your `nh os switch`
alias wraps the same build and switch and also shows a diff of what changed.

### Garbage collection
Old generations keep their store paths alive (they are **GC roots**). Nothing is deleted until you collect garbage:
- `nix-collect-garbage` deletes store paths that no root refers to.
- `sudo nix-collect-garbage -d` first deletes all *old* generations (so you lose those rollback points), then collects.
- `--delete-older-than 14d` keeps the last two weeks of generations.
- `nix.gc.automatic = true;` (with `nix.gc.options`) schedules it. Your config doesn't set this yet, so the store only grows.

Your `auto-optimise-store = true` setting is different: it hard-links identical files to save space, but never
deletes anything.

### The Nix language in ten minutes
Nix is a small language for describing configurations. Everything is an **expression** that produces a value.
| Construct | Example | Result / meaning |
| --- | --- | --- |
| Attribute set (like a dictionary) | `{ a = 1; b = "hi"; }` | Every binding ends with `;` |
| Nested shortcut | `{ a.b.c = 1; }` | Same as `{ a = { b = { c = 1; }; }; }` |
| List | `[ pkgs.git pkgs.curl ]` | Items separated by **spaces**, not commas |
| String interpolation | `"${greeting}, ${name}"` | Inserts values |
| Multi-line string | `'' echo hi ''` | Used for `shellHook` scripts |
| Local names | `let x = 3; in x * 2` | `6` |
| Function | `n: n * 2` | One argument, after the colon is the body |
| Function taking a set | `{ pkgs, ... }: { ... }` | Every NixOS module and Home Manager file starts like this; `...` means "ignore other arguments" |
| Default argument | `{ name, greeting ? "Hola" }:` | `greeting` is optional |
| `with` | `with pkgs; [ git curl ]` | Brings `pkgs.*` into scope, so `git` means `pkgs.git` |
| `inherit` | `{ inherit system; }` | Short for `{ system = system; }` |

The language is **lazy**: values are only computed when something needs them, which is why nixpkgs can hold a huge
package collection without evaluating every package each time you rebuild.

Try any of these with `nix eval --expr '...'` or the interactive `nix repl`.

## Example: reading your own configuration
A simplified slice of your `hosts/nixos/configuration.nix` (the real file also has a `let` block for your username and paths):
```nix
{ lib, pkgs, ... }:              # a function: NixOS passes these arguments in
{
  nix.settings = {
    experimental-features = [ "nix-command" "flakes" ];   # a list of two strings
    auto-optimise-store = true;
  };
  environment.systemPackages = with pkgs; [ git curl wget vim ];
}
```
Reading it as Nix: the file is a **function** that takes a set (`lib`, `pkgs` and anything else via `...`) and returns an attribute set of **options**. `nix.settings.experimental-features` is a nested attribute
path. `with pkgs;` lets the list say `git` instead of `pkgs.git`. NixOS merges this set with every other module
(Home Manager, nixos-hardware, your `virtualisation.nix`) into one big configuration, then builds it. That's why
`users.users.e4ght.extraGroups` can be set in two files and both lists are combined.

## Practice
1. Two store paths are both named `...-openssl-3.x`, with different hashes. Give one reason this can happen.
2. You want to try a risky kernel setting without making it the boot default. Which `nixos-rebuild` subcommand?
3. After `sudo nix-collect-garbage -d`, can you still roll back to last week's generation? Why or why not?
4. What does `let a = 2; b = a + 3; in a * b` evaluate to?
5. Find the bug: `environment.systemPackages = with pkgs; [ git, curl ];`
6. What does `...` mean in `{ pkgs, ... }:` at the top of a module?

*Answers:* 1) any build input differed (source, patches, build flags or a dependency), which changes the hash · 2) `test` (activates now, reboot undoes it) · 3) no: `-d` deletes all old generations before collecting, so only the current one remains · 4) 10 (a = 2, b = 5) · 5) Nix lists use spaces, not commas: `[ git curl ]` · 6) the function accepts and ignores any other arguments passed to it (NixOS passes more than you name).

## Apply it
On your machine:
1. Run `nixos-rebuild list-generations` and `ls -l /nix/var/nix/profiles/`, and match the generation numbers to
   the `system-N-link` symlinks.
2. Run `du -sh /nix/store` and `nix-store --gc --print-dead | wc -l` to see how much is collectable (it only
   prints, it doesn't delete).
3. Decide on a policy and, if you want one, add it to your configuration:
   ```nix
   nix.gc = { automatic = true; dates = "weekly"; options = "--delete-older-than 14d"; };
   ```
   Rebuild, then confirm the timer exists with `systemctl list-timers | grep nix-gc`.
4. Open `nix repl`, type `:l <nixpkgs>` and then `hello.version` or `lib.version` to poke at nixpkgs live (`:q` quits).

## Bridges
Declarative configuration is **hardening you can audit**: every open port, user and service is in a file you can
diff and roll back, which is the idea behind the bridge "Your own machine as a lab" (with sec.attack_surface).
It's the same principle as infrastructure-as-code in **cloud and modern networking** (net.cloud_modern).

## Summary
- NixOS is declarative: the configuration describes the whole system, and `nixos-rebuild` builds it.
- Store paths are named by a hash of all their inputs, so versions coexist and nothing is changed in place.
- Each switch makes a generation; roll back with `--rollback` or the boot menu. `test` activates without changing the boot default.
- Old generations keep store paths alive; `nix-collect-garbage -d` deletes them and their rollback points.
- Nix language: attribute sets with `;`, space-separated lists, `let ... in`, functions `x: ...` and `{ pkgs, ... }:`, plus `with` and `inherit`.
