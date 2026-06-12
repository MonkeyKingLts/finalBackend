# AGENTS.md

## Cursor Cloud specific instructions

### What this repo is
- This is the **"Awesome Bank API"** backend: FastAPI + SQLModel over SQLite, served by Uvicorn. It powers the Vue frontend in the sibling repo `/agent/repos/final` (remote `github.com/MonkeyKingLts/final`).
- Python project defined in `pyproject.toml` (requires Python >=3.10). There is **no lint script and no test suite** configured.

### Running the backend
- Dependencies are installed into a local virtualenv at `.venv` (see the startup update script). Activate it with `source .venv/bin/activate`.
- Start the API: `python -m uvicorn src.main:app --host 127.0.0.1 --port 8000`. It MUST bind `127.0.0.1:8000` because the frontend's Vite dev proxy targets that exact address (`/api/*` → `:8000`, stripping `/api`).
- `src/app.py:main()` runs the same thing with `reload=True`; `python -m src.app` also works.

### Gotchas
- **argon2 backend is required but not declared.** `src/security.py` calls `PasswordHash.recommended()`, which needs `pwdlib[argon2]`. `pyproject.toml` only lists bare `pwdlib`, so a plain `pip install -e .` is NOT enough — `pip install "pwdlib[argon2]"` must also run or the app crashes on import. The startup update script handles this.
- **Database:** SQLite at `database.db` (overridable via `DATABASE_URL`). It is committed and already seeded (users include `demo`, `alice`, `bob`, `carol`, `test`, etc.). Tables auto-create on startup. The `seed_*.sql` files only need to be re-run against a fresh/empty DB.
- **Seeded demo credentials:** `demo` / `12345678` (per `seed_demo_user.sql` and the live DB). Note the frontend's older AGENTS.md mentioned `password123`, which is incorrect.
