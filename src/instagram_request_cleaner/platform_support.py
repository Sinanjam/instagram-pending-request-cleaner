"""Small OS-specific primitives; never weaken account or click verification."""

import os
from pathlib import Path


def sync_directory(path: Path) -> None:
    """Flush the directory entry on POSIX; Windows has no O_DIRECTORY."""
    if os.name == "nt":
        # The caller flushes the file before atomic replacement. Python's
        # standard library cannot fsync a directory handle on Windows.
        return
    fd = os.open(path, os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def acquire_run_lock(path: Path):
    """Return an open, exclusively locked handle; close releases the OS lock."""
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    handle = path.open("a+b")
    try:
        if os.name == "nt":
            import msvcrt
            # Reserve byte zero even for an initially empty file.
            # Windows permits locking beyond EOF, so no write is necessary.
            handle.seek(0)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise BlockingIOError("Run lock unavailable") from exc
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return handle
    except BaseException:
        handle.close()
        raise


def browser_paths(which):
    """Find Firefox; on Windows Selenium Manager may provision geckodriver."""
    firefox = which("firefox")
    gecko = which("geckodriver")
    if os.name == "nt" and not firefox:
        for variable in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
            root = os.environ.get(variable)
            if root:
                for relative in ("Mozilla Firefox/firefox.exe", "Programs/Mozilla Firefox/firefox.exe"):
                    candidate = Path(root) / relative
                    if candidate.is_file():
                        return str(candidate), gecko
    return firefox, gecko
