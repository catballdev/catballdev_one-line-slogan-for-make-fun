"""Publish the make.fun competition slogan entry to the target output directory.

Reads ``line.txt`` from the directory containing this script and writes its
exact byte contents to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting
to ``/output``) deterministically with world-readable permissions (0644).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from ``MAKEFUN_OUTPUT_DIR`` or ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` next to this script into the resolved output directory."""
    # Resolve relative to __file__ so running from any working directory works.
    slogan_path = Path(__file__).resolve().parent / "line.txt"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_path = out_dir / "entry.txt"
    # Write raw bytes directly so output is byte-identical across platforms and locales.
    entry_path.write_bytes(slogan_path.read_bytes())
    # Ensure world-readable permissions regardless of the process umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
