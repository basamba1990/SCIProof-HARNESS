#!/usr/bin/env python3
"""Build the reduced SciProof pilot ZIP and SHA-256 inventory."""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "SciProof_PILOT_KIT_V2_CLEAN.zip"
SIDECAR = ROOT / "SciProof_PILOT_KIT_V2_CLEAN.zip.sha256"
INVENTORY = ROOT / "SHA256SUMS.txt"
ZIP_ROOT = "SciProof-Pilot-Kit-V2-Clean"
FIXED_TIME = (2026, 12, 8, 0, 0, 0)
EXCLUDED = {ARCHIVE.name, SIDECAR.name, INVENTORY.name}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def payload_files() -> list[Path]:
    return sorted(
        path for path in ROOT.rglob("*")
        if path.is_file()
        and path.name not in EXCLUDED
        and "__pycache__" not in path.parts
        and path.suffix not in {".pyc", ".pyo"}
    )


def build() -> None:
    payload = payload_files()
    if not payload:
        raise RuntimeError("No package files found")
    rows = [f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}" for path in payload]
    INVENTORY.write_text("\n".join(rows) + "\n", encoding="utf-8")
    if ARCHIVE.exists():
        ARCHIVE.unlink()
    members = payload + [INVENTORY]
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(members, key=lambda item: item.relative_to(ROOT).as_posix()):
            relative = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(f"{ZIP_ROOT}/{relative}", date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o100644 & 0xFFFF) << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    SIDECAR.write_text(f"{sha256(ARCHIVE)}  {ARCHIVE.name}\n", encoding="utf-8")
    print(f"Archive: {ARCHIVE}")
    print(f"Archive SHA-256: {sha256(ARCHIVE)}")
    print(f"Payload files: {len(payload)} plus SHA256SUMS.txt")
    print(f"Archive bytes: {ARCHIVE.stat().st_size}")


if __name__ == "__main__":
    build()
