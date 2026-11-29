"""Small, standard-library helpers for safer personal project workspaces."""
from __future__ import annotations

import hashlib
import json
import logging
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def create_workspace(root: str | Path, project_name: str) -> Path:
    """Create a non-destructive project directory structure."""
    base = Path(root).expanduser().resolve() / project_name
    for name in ("data/input", "data/working", "outputs", "checkpoints",
                 "backups", "logs", "manifests"):
        (base / name).mkdir(parents=True, exist_ok=True)
    return base


def configure_logging(workspace: str | Path) -> logging.Logger:
    """Configure a per-workspace file logger."""
    log_dir = Path(workspace) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(f"colibri.{Path(workspace).name}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    if not logger.handlers:
        handler = logging.FileHandler(log_dir / "project.log", encoding="utf-8")
        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        ))
        logger.addHandler(handler)
    return logger


def write_manifest(workspace: str | Path, project_name: str,
                   description: str = "") -> Path:
    """Write a simple manifest. Do not put secrets or personal data in it."""
    base = Path(workspace)
    manifest = {
        "project": project_name,
        "description": description,
        "created_utc": utc_stamp(),
        "format_version": 1,
    }
    target = base / "manifests" / "project.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return target


def sha256_file(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_checksum_manifest(files: Iterable[str | Path], output: str | Path) -> Path:
    """Write SHA-256 checksums for existing files."""
    rows = {}
    for item in files:
        path = Path(item)
        if path.is_file():
            rows[str(path)] = sha256_file(path)
    target = Path(output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return target


def verify_checksum_manifest(manifest_path: str | Path) -> dict[str, bool]:
    """Return verification status; missing or changed files are False."""
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    results = {}
    for filename, expected in manifest.items():
        path = Path(filename)
        results[filename] = path.is_file() and sha256_file(path) == expected
    return results


def make_backup(source: str | Path, backup_root: str | Path) -> Path:
    """Copy a workspace to a timestamped backup folder; never deletes source."""
    src = Path(source).expanduser().resolve()
    if not src.is_dir():
        raise NotADirectoryError(src)
    dest_root = Path(backup_root).expanduser().resolve()
    dest_root.mkdir(parents=True, exist_ok=True)
    dest = dest_root / f"{src.name}_{utc_stamp()}"
    shutil.copytree(src, dest)
    return dest
