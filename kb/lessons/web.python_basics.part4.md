---
id: lesson.web_python_basics.part4
topic: web.python_basics
part: 4
title: "Files, errors, modules and packages"
est_minutes: 40
sources:
  - https://docs.python.org/3/tutorial/inputoutput.html
  - https://docs.python.org/3/tutorial/errors.html
  - https://docs.python.org/3/tutorial/modules.html
  - https://docs.python.org/3/library/pathlib.html
  - https://docs.astral.sh/uv/
  - https://pyyaml.org/wiki/PyYAMLDocumentation
---

## Learn
Parts 1–3 lived inside one program's memory. Real scripts read and write files, cope with things going
wrong, and borrow code other people wrote.

### Files and paths
`pathlib.Path` represents a file path and knows how to join, check and read it:
```python
from pathlib import Path

kb = Path("kb")
topics_file = kb / "topics" / "tech.yaml"   # "/" joins path pieces on any OS
if topics_file.exists():
    text = topics_file.read_text(encoding="utf-8")
```
For writing, or reading bit by bit, use `with open(...)`:
```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("reviewed subnetting\n")
```
The `with` block is a **context manager**: when the block ends, even because of an error, the file is
closed for you. Modes: `"r"` read (default), `"w"` write (empties the file first!), `"a"` append.
For data, use a format with a library: `json.dump`/`json.load` for JSON, `yaml.safe_load` for YAML.
Always `safe_load`: plain YAML loading can be tricked into building arbitrary Python objects.

### Errors (exceptions)
When something goes wrong, Python **raises an exception**, such as `FileNotFoundError`, `KeyError`,
`ValueError` or `TypeError`. If nothing catches it, the program stops and prints a **traceback**: read
it from the *bottom* up, where the last line names the error and the line above shows where it happened.

```python
try:
    data = json.loads(path.read_text(encoding="utf-8"))
except FileNotFoundError:
    print("No backup file there.")
except json.JSONDecodeError as exc:
    print(f"Not valid JSON: {exc}")
```
- Catch the **specific** errors you expect and know how to handle. A bare `except:` hides real bugs.
- `raise ValueError("...")` raises your own error when input is wrong: fail loudly, early.
- `raise SystemExit("message")` ends a command-line script with that message and a failure status.

### Modules, packages and imports
- A **module** is any `.py` file. `import json` loads Python's own JSON module; `from app.services.quizzes import grade`
  loads one function from Kindling's `backend/app/services/quizzes.py`.
- A **package** is a folder of modules (often with an `__init__.py`). `app.services` is a package.
- The **standard library** ships with Python (`json`, `pathlib`, `os`, `argparse`, `getpass`...).
  **Third-party packages** (FastAPI, PyYAML, cryptography) come from PyPI, the Python Package Index.
- Third-party packages go into a **virtual environment** (a private folder of packages for one project),
  not the whole system. Kindling uses **uv** for this: `backend/pyproject.toml` lists what the project
  needs, `backend/uv.lock` pins the exact versions, and `uv run ...` runs a command inside that
  environment. Every dependency is someone else's code running with your permissions, which is why
  Kindling's rules say to justify each one and `make audit` checks them for known vulnerabilities.

### Scripts vs modules: `__name__ == "__main__"`
```python
def main() -> None:
    ...

if __name__ == "__main__":
    main()
```
`main()` runs only when the file is started directly (`python thatfile.py` or `python -m package.module`),
not when another file imports it. `python -m app` runs Kindling's `backend/app/__main__.py`.

**Analogy (kitchen):** modules are stations on the line (grill, garde manger, pastry); `import` is
calling for something from another station instead of making it yourself. Third-party packages are
suppliers: the lockfile is the standing order with exact brands and sizes, so Tuesday's delivery
matches Monday's. Exceptions are a cook calling "86 the salmon!": the problem is announced at once and
whoever is responsible (the `except`) decides what to serve instead, rather than plating something wrong.

## Example: `make backup`
`make backup` runs `uv run python -m app.backup_cli export`. The heart of
`backend/app/backup_cli.py`:
```python
def do_export(encrypted: bool) -> None:
    with init_db(DB_PATH)() as session:
        data = export_data(session)
    if encrypted:
        data = encrypt(data, _ask_passphrase(confirm=True))
    out_dir = DATA_DIR / "backups"
    out_dir.mkdir(mode=DIR_MODE, parents=True, exist_ok=True)
    name = f"kindling-{utcnow():%Y%m%d-%H%M%S}{'-encrypted' if encrypted else ''}.json"
    path = out_dir / name
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, FILE_MODE)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print(f"Backup written to {path}")
```
1. `with ... as session`: a context manager again, this time for a database session that is closed
   when the block ends.
2. `DATA_DIR / "backups"` builds a path with `pathlib`; `mkdir(..., exist_ok=True)` doesn't complain
   if the folder is already there. `DIR_MODE` is `0o700` (owner only, like `chmod 700`).
3. The f-string builds a name like `kindling-20261213-091500.json`, adding `-encrypted` when needed
   (that `'...' if encrypted else ''` is a one-line `if`).
4. `os.open` with `O_EXCL` creates the file with mode `0o600` and **fails** if the file already exists,
   so it can never overwrite an old backup or follow a file someone else planted.
5. `json.dump` writes the data; the `with` block closes the file.

And the error side, from `do_import` in the same file:
```python
try:
    backup = decode(blob, passphrase)
except BackupError as exc:
    raise SystemExit(f"Can't import: {exc}") from exc
```
A wrong passphrase or tampered file raises `BackupError` (a custom exception class defined in
`backend/app/services/backup.py`), which becomes a clear message and a clean exit instead of a traceback.

## Practice
1. Which file mode would wipe an existing file's contents: `"r"`, `"w"` or `"a"`?
2. Why is `with open(...) as f:` better than calling `open` and remembering to close the file?
3. A traceback ends with `KeyError: 'net.dns'`. What went wrong, most likely?
4. Which YAML loading function should you use on any file, and why?
5. What is the difference between `backend/pyproject.toml` and `backend/uv.lock`?
6. You `import` a module that has `if __name__ == "__main__": main()` at the bottom. Does `main()` run?

*Answers:* `"w"` · the file is closed automatically when the block ends, even if an error happens · code looked up a dict key that doesn't exist (use `.get()` or check with `in`) · `yaml.safe_load`, because it only builds plain data, never arbitrary Python objects · pyproject lists what the project needs (with minimum versions); uv.lock pins the exact versions installed · no, only when the file is run directly.

## Apply it
Write a real script that reads Kindling's knowledge base:
1. Make `~/py-practice/kb_stats.py`. Import `sys`, `yaml` and `Path`.
2. In a `main()` function, loop over `Path.home() / "Projects/kindling/kb/topics"` with `.glob("*.yaml")`,
   load each with `yaml.safe_load(p.read_text(encoding="utf-8"))`, and count topics per `field` in a dict.
3. Wrap the load in `try` / `except yaml.YAMLError` that prints the file name and carries on.
4. Print the counts sorted by field, and guard it with `if __name__ == "__main__":`.
5. Run it with Kindling's environment, which already has PyYAML: `cd ~/Projects/kindling`,
   `nix develop`, then `cd backend && uv run python ~/py-practice/kb_stats.py`.
6. Break it on purpose: change the folder name to one that doesn't exist and see what happens. Then
   decide whether to check `.exists()` first or catch the error.

## Bridges
The `0o600`/`0o700` modes in the backup code are the same permissions you know from linux.permissions,
just set from Python. Pinned lockfiles and `make audit` are software supply-chain security, a Security+
theme in sec.vuln_mgmt. Next steps on the web path: web.fastapi (Python serving HTTP) and
web.databases_sql (Python talking to SQLite).

## Summary
- `pathlib.Path` joins and reads paths; `with open(...)` closes files for you; `"w"` overwrites.
- Use `json` and `yaml.safe_load` for data files, never unsafe YAML loading.
- Exceptions announce problems; catch the specific ones you can handle, and read tracebacks bottom up.
- Modules are files, packages are folders; third-party packages live in a virtual environment managed by uv, pinned by `uv.lock`.
- `if __name__ == "__main__":` makes a file usable both as a script and as an importable module.
