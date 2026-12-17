# Windows 10/11 (PowerShell)

Native Windows support is experimental until validated on the target machine. Python 3.11+ and Firefox are required. No WSL, Nix or administrator privileges are required for the cleaner itself.

## Setup

Install Python, Git and Firefox from their official distributions if missing. In PowerShell, from a checkout of this repository:

```powershell
py -3 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
$env:PYTHONUTF8 = "1"
& $python -m pip install .
& $python -m instagram_request_cleaner --help
```

Selenium Manager can obtain geckodriver on first browser startup if it is not on PATH. It requires internet access; if necessary, install geckodriver from the official Mozilla GitHub releases and put its directory on PATH. Firefox is discovered on PATH or in common Windows installation locations.

## Archive and dedicated browser

Keep the export OUTSIDE the repository. Replace the sample names with your actual ones.

```powershell
$archive = "$HOME\Downloads\instagram-export.zip"
$account = "example_owner"
$state = "$env:LOCALAPPDATA\instagram-request-cleaner"
$profile = "$state\firefox-profile"
New-Item -ItemType Directory -Force -Path $profile | Out-Null
$firefox = "$env:ProgramFiles\Mozilla Firefox\firefox.exe"
& $firefox -no-remote -profile $profile
```

Adjust the Firefox executable path if installed elsewhere. Sign in manually in this dedicated Firefox, verify your own account, and close that Firefox before starting the cleaner. Do not use your daily browser profile.

If migrating from Linux, obtain a fresh archive or safely copy matching progress/deferred state (without overwriting new state). Check status before any withdrawals.

```powershell
& $python -m instagram_request_cleaner --archive $archive --dry-run
& $python -m instagram_request_cleaner --archive $archive --status
& $python -m instagram_request_cleaner --archive $archive --account $account --inspect-user example_user
```

Replace example_user with one account from the export. This inspect is read-only.

Only after verification and explicit authorization, try one withdrawal:

```powershell
& $python -m instagram_request_cleaner --archive $archive --account $account --apply --limit 1
$LASTEXITCODE
```

The owner types APPLY. Exit 3 means stop; never automatically restart. Do not try to bypass account restrictions or security checks. Monitor counts via --status. Audit files reside in the local state directory and contain private account names.

## Development / Codex

Open the checkout with local Codex, which can inspect Windows processes and run PowerShell locally. Give it the archive path and expected username, not your password. Follow AGENTS.md. CI exercises synthetic offline data, not live accounts.

```powershell
& $python -m unittest discover -s tests -v
```

The Windows file implementation flushes data before an atomic replacement but cannot fsync the directory via Python's standard library. Keep backups of local state; power-loss durability is not identical to Linux.
