"""Seatbelt for raw data files.

architecture.md decision 5: "Every stage writes a new file; raw data is never
overwritten." Python's normal write mode silently destroys an existing file, so
every collector routes its output through here instead.

Refuses to clobber an existing non-empty file. To replace one deliberately,
pass --replace on the command line.
"""
import os, sys

def safe_path(path):
    """Return `path` if it is safe to write. Otherwise explain and exit."""
    replace = "--replace" in sys.argv
    if os.path.exists(path) and os.path.getsize(path) > 0:
        if not replace:
            size = os.path.getsize(path)
            sys.exit(
                f"\nREFUSING TO OVERWRITE\n"
                f"  {path} already exists ({size:,} bytes).\n\n"
                f"  Raw data is never overwritten (architecture.md decision 5) — a\n"
                f"  re-run that silently replaced it would destroy the only copy.\n\n"
                f"  Either rename the existing file, or re-run with --replace if you\n"
                f"  genuinely mean to discard it.\n")
        print(f"  [--replace] discarding existing {path}", flush=True)
    return path
