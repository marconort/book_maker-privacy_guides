#!/usr/bin/env python3
"""
diff_content.py — Compara la versión actual del upstream con la registrada
previamente y genera un informe de archivos nuevos, modificados y eliminados
en la carpeta docs/ de privacyguides.org.

Uso:
    python scripts/diff_content.py [--prev-commit <hash>]

Si no se indica --prev-commit, lee changelog/upstream-version.txt.
"""

import argparse
import subprocess
import sys
from pathlib import Path

UPSTREAM_DIR = Path(__file__).resolve().parent.parent / "upstream" / "privacyguides.org"
VERSION_FILE = Path(__file__).resolve().parent.parent / "changelog" / "upstream-version.txt"
REPORT_FILE = Path(__file__).resolve().parent.parent / "changelog" / "last-diff.md"


def run(cmd: list[str], cwd: Path | None = None) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if result.returncode != 0:
        print(f"Error: {' '.join(cmd)}\n{result.stderr}", file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def get_prev_commit() -> str | None:
    if VERSION_FILE.exists():
        return VERSION_FILE.read_text().strip().split("\n")[0]
    return None


def diff(prev_commit: str) -> dict[str, list[str]]:
    output = run(
        ["git", "diff", "--name-status", f"{prev_commit}..HEAD", "--", "docs/"],
        cwd=UPSTREAM_DIR,
    )
    changes: dict[str, list[str]] = {"added": [], "modified": [], "deleted": [], "renamed": []}
    for line in output.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        status = parts[0][0]
        if status == "A":
            changes["added"].append(parts[1])
        elif status == "M":
            changes["modified"].append(parts[1])
        elif status == "D":
            changes["deleted"].append(parts[1])
        elif status == "R":
            changes["renamed"].append(f"{parts[1]} -> {parts[2]}")
    return changes


def main() -> None:
    parser = argparse.ArgumentParser(description="Detectar cambios en upstream")
    parser.add_argument("--prev-commit", default=None, help="Commit anterior para comparar")
    args = parser.parse_args()

    prev = args.prev_commit or get_prev_commit()
    if not prev:
        print("No hay versión anterior registrada. Ejecuta fetch_upstream.py primero.", file=sys.stderr)
        sys.exit(1)

    current = run(["git", "rev-parse", "HEAD"], cwd=UPSTREAM_DIR)
    if prev == current:
        print("No hay cambios desde la última versión registrada.")
        return

    changes = diff(prev)

    lines = [
        f"# Diff upstream: {prev[:8]} → {current[:8]}",
        "",
        f"- **Commit anterior:** `{prev}`",
        f"- **Commit actual:** `{current}`",
        "",
        f"## Archivos nuevos ({len(changes['added'])})",
        *[f"- `{f}`" for f in changes["added"]],
        "",
        f"## Archivos modificados ({len(changes['modified'])})",
        *[f"- `{f}`" for f in changes["modified"]],
        "",
        f"## Archivos eliminados ({len(changes['deleted'])})",
        *[f"- `{f}`" for f in changes["deleted"]],
        "",
    ]
    if changes["renamed"]:
        lines += [f"## Archivos renombrados ({len(changes['renamed'])})"]
        lines += [f"- `{r}`" for r in changes["renamed"]]
        lines.append("")

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines))
    print(f"Informe generado en {REPORT_FILE}")
    print(f"  Nuevos: {len(changes['added'])}, Modificados: {len(changes['modified'])}, Eliminados: {len(changes['deleted'])}")


if __name__ == "__main__":
    main()
