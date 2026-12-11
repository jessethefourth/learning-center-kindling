"""Command-line backups: `make backup`, `make backup-encrypted`, `make restore FILE=...`.

Backups go to data/backups/ with owner-only permissions (600), like the database itself.
Passphrases are typed at a hidden prompt (getpass), never passed on the command line, where
they'd be saved in your shell history and visible to other programs.
"""

import argparse
import getpass
import json
import os
import sys
from pathlib import Path

from app.config import DATA_DIR, DB_PATH
from app.db.models import utcnow
from app.db.session import DIR_MODE, FILE_MODE, init_db, transaction
from app.services.backup import BackupError, decode, encrypt, export_data, restore


def _ask_passphrase(confirm: bool) -> str:
    p = getpass.getpass("Passphrase (12+ characters): ")
    if len(p) < 12:
        raise SystemExit("Passphrase must be at least 12 characters.")
    if confirm and getpass.getpass("Again: ") != p:
        raise SystemExit("Passphrases didn't match.")
    return p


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


def do_import(file: Path) -> None:
    blob = json.loads(file.read_text(encoding="utf-8"))
    passphrase = None
    if isinstance(blob, dict) and blob.get("format") == "kindling-backup-encrypted":
        passphrase = _ask_passphrase(confirm=False)
    try:
        backup = decode(blob, passphrase)
    except BackupError as exc:
        raise SystemExit(f"Can't import: {exc}") from exc
    if input("This replaces ALL current progress. Type 'restore' to continue: ") != "restore":
        raise SystemExit("Cancelled; nothing changed.")
    with transaction(init_db(DB_PATH)) as session:
        counts = restore(session, backup)
    print("Restored:", ", ".join(f"{v} {k}" for k, v in counts.items()))
    print("Restart `make api` / `make serve` if it's running.")


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m app.backup_cli")
    sub = parser.add_subparsers(dest="cmd", required=True)
    exp = sub.add_parser("export")
    exp.add_argument("--encrypt", action="store_true")
    imp = sub.add_parser("import")
    imp.add_argument("file", type=Path)
    args = parser.parse_args()
    if args.cmd == "export":
        do_export(args.encrypt)
    else:
        do_import(args.file)


if __name__ == "__main__":
    sys.exit(main())
