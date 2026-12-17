# Codex / development instructions

- Preserve fail-closed behavior: no click unless the signed-in account, target, requested state, exact confirmation, and post-action state are verified.
- Start with offline tests and CLI help. Use only synthetic data in tests and CI; no live Instagram actions in CI.
- On Windows, use native Python 3.11+ with an isolated virtual environment and a dedicated Firefox profile. See docs/windows.md.
- Before any live run, ask the owner to supply the local archive path and expected username. Never read or transmit passwords, cookies, browser profile contents, real exports or unsanitized logs; never commit them.
- Start with --dry-run, --status, and then a read-only --inspect-user. For an authorized live test, use --apply --limit 1 (owner enters APPLY), check the audit outcome, then discuss further bounded batches.
- On exit 3, CAPTCHA, challenge, action restriction, unexpected modal, wrong identity or uncertain result, stop. Do not auto-restart, change IP, disable guards or click by alternate methods to force a result. Exit 1 requires diagnosis before any retry.
- Keep state outside the repository. Preserve progress and deferred records; back up before any migration. Never silently reset them.
- Diagnose issues locally using redacted error summaries. Make minimal tested changes on a branch; do not push private data or automatically merge/publish.
- For code changes, run python -m unittest discover -s tests -v and python scripts/privacy_scan.py (privacy scan from a clean source checkout, without a venv or build outputs).
