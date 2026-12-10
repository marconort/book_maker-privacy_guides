#!/usr/bin/env python3
"""
fetch_upstream.py — Descarga o actualiza la copia local del repositorio
privacyguides/privacyguides.org en la carpeta `upstream/`.

Registra el commit descargado en changelog/upstream-version.txt para
que diff_content.py pueda compararlo con la versión anterior.
"""

import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/privacyguides/privacyguides.org.git"
UPSTREAM_DIR = Path(__file__).resolve().parent.parent / "upstream" / "privacyguides.org"
VERSION_FILE = Path(__file__).resolve().parent.parent / "changelog" / "upstream-version.txt"


def run(cmd: list[str], cwd: Path | None = None) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if result.returncode != 0:
        print(f"Error ejecutando: {' '.join(cmd)}", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def fetch() -> str:
    if UPSTREAM_DIR.exists():
        print(f"Actualizando {UPSTREAM_DIR} ...")
        run(["git", "fetch", "--depth", "1", "origin", "main"], cwd=UPSTREAM_DIR)
        run(["git", "reset", "--hard", "origin/main"], cwd=UPSTREAM_DIR)
    else:
        print(f"Clonando {REPO_URL} en {UPSTREAM_DIR} ...")
        UPSTREAM_DIR.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--depth", "1", REPO_URL, str(UPSTREAM_DIR)])

    commit = run(["git", "rev-parse", "HEAD"], cwd=UPSTREAM_DIR)
    date = run(["git", "log", "-1", "--format=%ci"], cwd=UPSTREAM_DIR)

    VERSION_FILE.parent.mkdir(parents=True, exist_ok=True)
    VERSION_FILE.write_text(f"{commit}\n{date}\n")

    print(f"Commit upstream: {commit} ({date})")
    return commit


if __name__ == "__main__":
    fetch()
