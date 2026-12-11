# Kindling commands. Run them inside the dev shell: `nix develop`, then `make <target>`.
# `make help` lists them.

.PHONY: help install api web serve test lint format kb-check audit hooks db-reset backup backup-encrypted restore

help:
	@echo "make install   install backend + frontend dependencies from the lockfiles"
	@echo "make api       run the backend on 127.0.0.1:8000"
	@echo "make web       run the frontend on 127.0.0.1:5173"
	@echo "make serve     production mode: build the frontend, serve everything on 127.0.0.1:8000"
	@echo "make test      run all tests"
	@echo "make lint      check code style and types (no changes)"
	@echo "make format    auto-format code"
	@echo "make kb-check  validate the knowledge base"
	@echo "make audit     check dependencies for known vulnerabilities"
	@echo "make hooks     enable the git pre-commit hook (runs make lint)"
	@echo "make db-reset  back up the progress database, then delete it (next start re-imports placement)"
	@echo "make backup    export progress to data/backups/ (add -encrypted for a passphrase-protected file)"
	@echo "make restore FILE=path   restore progress from a backup file (asks to confirm)"

# --frozen / ci: install exactly what the lockfiles say, and fail if they're out of date.
install: hooks
	cd backend && uv sync --frozen
	cd frontend && npm ci

api:
	cd backend && uv run python -m app

web:
	cd frontend && npm run dev

# One process, one port, strict security headers on every file, no auto-reload.
serve:
	cd frontend && npm run build
	cd backend && uv run python -m app --serve

test:
	cd backend && uv run pytest -q
	cd frontend && npm test

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .
	cd frontend && npm run lint

format:
	cd backend && uv run ruff check --fix . && uv run ruff format .
	cd frontend && npm run format

kb-check:
	cd backend && uv run python -m app.kb.check

audit:
	cd backend && uv export --frozen --format requirements-txt --no-emit-project > ../data/.audit-requirements.txt \
		&& uv run pip-audit --disable-pip -r ../data/.audit-requirements.txt; \
		status=$$?; rm -f ../data/.audit-requirements.txt; exit $$status
	cd frontend && npm audit --omit=dev
	@echo "-- dev tools too: Vite is a dev dependency but it runs a network listener"
	cd frontend && npm audit

hooks:
	git config core.hooksPath .githooks

# umask 077: anything created here is owner-only (mode 600), like the database itself.
# `.backup` copies safely even while the app has the database open.
db-reset:
	@umask 077; db=data/kindling.sqlite; \
	if [ ! -f $$db ]; then echo "no database at $$db, nothing to reset"; exit 0; fi; \
	mkdir -p data/backups && ts=$$(date +%Y%m%d-%H%M%S) && \
	sqlite3 $$db ".backup data/backups/kindling-$$ts.sqlite" && \
	rm -f $$db $$db-wal $$db-shm && \
	echo "backed up to data/backups/kindling-$$ts.sqlite and removed $$db (stop and restart make api)"

backup:
	cd backend && uv run python -m app.backup_cli export

backup-encrypted:
	cd backend && uv run python -m app.backup_cli export --encrypt

restore:
	@test -n "$(FILE)" || (echo "usage: make restore FILE=data/backups/kindling-....json" && exit 1)
	cd backend && uv run python -m app.backup_cli import "$(abspath $(FILE))"
