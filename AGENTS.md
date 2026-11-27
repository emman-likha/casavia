# Agent Rules

These rules apply to every AI agent working in this repository.

## Bug reports: explain first, fix only when asked

When the user pastes a bug (an error message, stack trace, failing test output, log, or a description of unexpected behavior):

1. **Do not edit any code yet.**
2. **Explain the bug.** State what the error means, where it comes from (file and line when possible), and the likely root cause. Read the relevant code before explaining. Do not guess.
3. **If the bug is unclear, ask questions first.** For example: steps to reproduce, expected vs. actual behavior, environment, or recent changes. Do not invent a cause.
4. **Explain how to fix it manually.** Give clear step-by-step instructions the user can follow themselves, including which file(s) to change and what to change. Short code snippets showing the change are fine.
5. **Fix it only when the user says "fix it"** (or clearly asks you to apply the fix, e.g. "go ahead and fix", "apply the fix"). Only then edit the code, and afterwards verify the fix (run the relevant tests/build when possible) and report the result.

This rule overrides any default or skill behavior that would fix bugs automatically.

## Tech stack changes: keep the setup docs in sync

The setup docs live in [docs/setup/](docs/setup/):

- [TECH_STACK.md](docs/setup/TECH_STACK.md) lists every tool and what it is for.
- [Step-by-Step Guide Next.js + Wagtail SEO Site with RAG Chatbot.md](docs/setup/Step-by-Step%20Guide%20Next.js%20+%20Wagtail%20SEO%20Site%20with%20RAG%20Chatbot.md) is the step-by-step setup guide.

Whenever the tech stack changes (a tool, library, framework, service or version is added, removed, replaced or upgraded, whether in code, dependency files, Docker/Compose files, CI config, or in `TECH_STACK.md` itself), in the same task:

1. **Update `TECH_STACK.md`**: the tables, the cost column, and the "How the pieces fit together" diagram if the architecture changed.
2. **Update the step-by-step guide**: the overview table, the prerequisites, and every step affected by the change (install commands, config snippets, environment variables, Docker/Compose services, CI/CD and deploy steps). Remove steps for tools that are no longer used, and add steps for new ones in the right order.
3. **Keep both docs consistent** with each other and with the actual code (same tool names, versions and commands).
4. **Tell the user** which sections of each doc were changed.

If it is unclear whether a change affects the stack or how a step should be rewritten, ask the user before editing the docs.

## New components and functions: always add unit tests

Whenever you add a component, function, class or method, in the same task create a folder named after it and put its unit tests there.

**Backend (Django / Wagtail, pytest):** `backend/<app>/tests/<name>/test_<name>.py`

```text
backend/cms/
├── views.py                      # def get_page(...)
└── tests/
    ├── __init__.py
    └── get_page/
        ├── __init__.py
        └── test_get_page.py
```

- Every `tests/` folder and every `<name>/` folder needs an empty `__init__.py`.
- An app cannot have both `tests.py` and a `tests/` folder. When you create `tests/` in an app, move any existing tests from `tests.py` into the new folders and delete `tests.py`.
- Use `snake_case` folder names for functions (`get_page/`) and the class name in `snake_case` for classes (`HomePage` → `home_page/`).
- Use `@pytest.mark.django_db` for tests that touch the database.

**Frontend (Next.js, Vitest + React Testing Library):** the folder holds the code and its test.

```text
frontend/src/components/ChatWidget/
├── ChatWidget.tsx
└── ChatWidget.test.tsx

frontend/src/lib/formatDate/
├── formatDate.ts
└── formatDate.test.ts
```

- Vitest and React Testing Library are not installed yet. When the first frontend test is added, install them, add a `"test": "vitest"` script to `frontend/package.json`, and update the setup docs (see "Tech stack changes" above).

**For every new function or component:**

1. Write at least one test for the normal case, plus tests for edge cases and errors (empty input, invalid input, missing data, failed API calls).
2. When you add a function to an existing file, add its own folder and test file; do not put its tests into another function's folder.
3. Run the tests with `./scripts/test.sh` (see [README.md](README.md#testing)) and report the result to the user. If tests fail, say so and show the output.
4. If you change how tests are run (the script, commands or folder layout), update the Testing section of [README.md](README.md) in the same task.

## New files: decide whether they belong in .gitignore

Whenever a new file or folder appears in the repo, whether you created it, a command you ran created it (installs, builds, tests, migrations, tools), or the user mentions it, review it like a senior developer before the task ends. Run `git status --short` to see what is new.

For each new untracked file or folder, ask:

1. **Is it a secret?** API keys, tokens, passwords, private keys, certificates, `.env` files, cloud credentials, service-account JSON. → **Ignore it.** If a secret is already committed, tell the user right away: ignoring it is not enough, so the secret must be rotated and removed from git history.
2. **Is it generated?** Build output, compiled files, caches, coverage reports, logs, `collectstatic` output, lock files that tools create in temp folders. Anything a command can recreate. → **Ignore it.**
3. **Is it installed dependencies?** `node_modules/`, `.venv/`, downloaded models or packages. → **Ignore it.** Commit the manifest instead (`requirements.txt`, `package.json`, `package-lock.json`).
4. **Is it local or personal?** Local databases (`db.sqlite3`), uploaded media, editor or OS files, personal tool settings (`.claude/settings.local.json`), personal notes. → **Ignore it.**
5. **Is it large or binary data** that is not a source asset (database dumps, datasets, model weights, video)? → **Ignore it**, and suggest where it should live instead.
6. **Does the team or CI need it to build, run or test the project?** Source code, migrations, config, Dockerfiles, CI workflows, docs, `.env.example`, lock files (`package-lock.json`), shared editor settings. → **Keep it tracked.** Never ignore these.

Then:

- Add new patterns to the matching section of [.gitignore](.gitignore) (secrets, Python, Node, logs, editors, project-specific). Prefer a precise pattern (`backend/db.sqlite3`) over a broad one (`*.sqlite3`) unless the broad one is clearly right.
- When you ignore a pattern that would also match a file the team needs, add a `!` exception (like `!.env.example`).
- Verify with `git check-ignore -v <path>` that ignored files are ignored, and that files that must stay tracked are not.
- Run `git ls-files -ci --exclude-standard` to find files that are already committed but now match an ignore rule. Ask the user before removing any of them from git with `git rm --cached`.
- If you are unsure whether a file should be shared (for example a config file that might hold machine-specific values), ask the user instead of guessing.
- Tell the user what you added to `.gitignore` and why, in one line per pattern.
