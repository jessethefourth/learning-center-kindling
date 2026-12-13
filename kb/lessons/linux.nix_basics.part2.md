---
id: lesson.linux_nix_basics.part2
topic: linux.nix_basics
part: 2
title: "Flakes and dev shells: reading Kindling's flake.nix"
est_minutes: 40
sources:
  - https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake
  - https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-develop
  - https://wiki.nixos.org/wiki/Flakes
---

## Learn
Part 1 showed that a store path is determined by its inputs. But where do the inputs come from? Without
flakes, `<nixpkgs>` means "whatever channel this machine happens to have", so the same file can build different
things on different days. **Flakes** fix that by recording exactly which version of every input was used.
(Flakes are still marked experimental, which is why your configuration enables
`experimental-features = [ "nix-command" "flakes" ];`.)

### The shape of a flake
A flake is a folder (usually a git repository) with a `flake.nix` at the top:
```nix
{
  description = "...";
  inputs  = { nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable"; };
  outputs = { self, nixpkgs }: { /* what this flake provides */ };
}
```
- **inputs**: other flakes this one depends on, by URL (`github:owner/repo/branch`, `path:...`, `git+https://...`).
- **outputs**: a function that receives the fetched inputs and returns a set of things with standard names:
| Output | Used by |
| --- | --- |
| `devShells.<system>.default` | `nix develop` |
| `packages.<system>.default` | `nix build`, `nix run` |
| `nixosConfigurations.<hostname>` | `nixos-rebuild switch --flake .#<hostname>` (your `~/nixos-config` defines `nixosConfigurations.nixos`) |
| `formatter.<system>` | `nix fmt` |

`<system>` is the platform, such as `x86_64-linux`. Outputs are per platform because a package built for an
Intel laptop won't run on an ARM board.

### flake.lock: the pin
The first time a flake is evaluated, Nix writes `flake.lock`, recording for each input the **exact git revision**
and a **narHash** (a hash of its contents). After that, every build on every machine uses those exact versions until
you deliberately update. That's why Kindling's lock says nixpkgs is a specific `rev`, even though `flake.nix` only
says "nixos-unstable".

| Command | What it does |
| --- | --- |
| `nix flake metadata` | Show the inputs and the revisions they're locked to |
| `nix flake show` | List the flake's outputs |
| `nix flake update` | Update **all** inputs to their latest versions and rewrite `flake.lock` |
| `nix flake update nixpkgs` | Update only the named input |
| `nix flake check` | Evaluate the outputs and run any checks |

Commit `flake.lock` along with `flake.nix`: the lock *is* the reproducibility. An update is then a normal,
reviewable diff that you can revert.

**Gotcha:** in a git repository, a flake only sees files that git tracks. A new file you haven't `git add`-ed is
invisible to the build, which gives confusing "file not found" errors.

### Running software without installing it
| Command | Effect |
| --- | --- |
| `nix develop` | Enter the flake's dev shell (its `devShells.<system>.default`) |
| `nix shell nixpkgs#nmap` | A shell with `nmap` on `PATH`; it's gone when you exit |
| `nix run nixpkgs#cowsay -- hi` | Run a package's main program once; arguments after `--` go to it |
| `nix build` | Build the default package, leaving a `./result` symlink |

Nothing is "installed" in the traditional sense: the packages land in the store and are garbage-collectable once
no profile or shell refers to them. **direnv** with **nix-direnv** (you have both enabled in Home Manager) can
enter a project's dev shell automatically when you `cd` into it, if the project has an `.envrc` containing
`use flake`. Kindling doesn't have one yet; you enter its shell by hand.

**Analogy (banking):** `flake.nix` is the loan application ("we want a nixpkgs from the unstable branch").
`flake.lock` is the signed closing statement: the exact rate, the exact amount, dated and binding. Everyone works
from the closing statement, and changing it takes a deliberate new signature (`nix flake update`).

## Example: Kindling's flake.nix, line by line
```nix
inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
```
One input: the unstable branch of nixpkgs. The exact commit is pinned in `flake.lock`.

```nix
outputs = { self, nixpkgs }:
  let
    systems = [ "x86_64-linux" "aarch64-linux" ];
    forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
  in
```
`outputs` is a function receiving the inputs. `forAllSystems` is a small helper function: `genAttrs` turns the list
of systems into a set `{ x86_64-linux = ...; aarch64-linux = ...; }`, calling `f` with that platform's package set.
(`legacyPackages` is just the name nixpkgs uses for its full package collection; "legacy" doesn't mean old.)

```nix
devShells = forAllSystems (pkgs:
  let python = pkgs.python312; in
  {
    default = pkgs.mkShell {
      packages = [ python pkgs.uv pkgs.nodejs_22 pkgs.sqlite pkgs.git pkgs.gnumake ];
```
`mkShell` builds an environment, not an app. `packages` are put on `PATH` when you run `nix develop`, so
everyone gets the same Python, Node, uv, SQLite, git and make.

```nix
      UV_PYTHON_DOWNLOADS = "never";
      UV_PYTHON = "${python}/bin/python3";
      LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [ pkgs.stdenv.cc.cc.lib ];
      shellHook = '' echo "Kindling dev shell: ..." '';
```
Any other attribute becomes an **environment variable** in the shell. `"${python}/bin/python3"` interpolates the
Python package into its full store path, so uv uses Nix's Python instead of downloading one.
`LD_LIBRARY_PATH` tells the system where to find shared libraries: some Python packages ship pre-compiled code that
expects the C++ runtime library, which NixOS doesn't put in a global location, so it's added for this shell only.
`shellHook` is a bash snippet that runs when the shell starts.

The result: `nix develop -c make kb-check` (`-c` runs one command inside the shell and exits) works identically on
any machine with Nix, which is the whole point.

## Practice
1. `flake.nix` says `nixos-unstable`, yet two months later the dev shell still has the same Python version. Why?
2. Which command updates only nixpkgs in a flake that has three inputs?
3. You add `kb/new.yaml` to a flake-based project and a Nix build says it doesn't exist. What's the likely cause?
4. What's the difference between `nix shell nixpkgs#nmap` and adding `nmap` to `environment.systemPackages`?
5. In Kindling's `mkShell`, what does `UV_PYTHON_DOWNLOADS = "never";` turn into inside the shell?
6. Which flake output does `sudo nixos-rebuild switch --flake ~/nixos-config#nixos` read?

*Answers:* 1) `flake.lock` pins the exact nixpkgs revision until someone runs `nix flake update` · 2) `nix flake update nixpkgs` · 3) the file isn't tracked by git yet; `git add` it · 4) `nix shell` is temporary for that shell session; `systemPackages` makes it part of every future system generation · 5) an environment variable `UV_PYTHON_DOWNLOADS` with the value `never` · 6) `nixosConfigurations.nixos`.

## Apply it
Make a throwaway dev shell for your security lab tools:
```bash
mkdir -p ~/scratch/labshell && cd ~/scratch/labshell && git init
```
Write a `flake.nix` modeled on Kindling's, with a `devShells.x86_64-linux.default` built by `mkShell` that
includes `pkgs.nmap`, `pkgs.tcpdump` and `pkgs.jq`, plus a `shellHook` that echoes a reminder to stay on your own
lab network. Then `git add flake.nix`, run `nix develop`, and check `which nmap` points into `/nix/store`. Open the
generated `flake.lock`, compare its nixpkgs `rev` with `nix flake metadata ~/Projects/kindling`, and explain why
they may differ. Optional: add an `.envrc` with `use flake`, run `direnv allow`, and watch the shell load when you `cd` in.

## Bridges
Pinning every input is the same idea as a software bill of materials and dependency pinning in **vulnerability
management** (sec.vuln_mgmt): you can say exactly which version of every library you ship, and update it on purpose.
Kindling's own `uv.lock` and `package-lock.json` apply the same discipline to Python and JavaScript, and your daily
driver as a declarative lab is the bridge to **attack surface** reduction (sec.attack_surface).

## Summary
- A flake has `inputs` (by URL) and `outputs` (a function returning standard sets like `devShells`, `packages`, `nixosConfigurations`).
- `flake.lock` pins each input to an exact revision and hash; update deliberately with `nix flake update [input]` and commit the lock.
- `nix develop`, `nix shell` and `nix run` give you tools without installing them system-wide.
- In `mkShell`, `packages` go on `PATH` and other attributes become environment variables; `shellHook` runs on entry.
- Flakes in git only see tracked files: `git add` new files before building.
