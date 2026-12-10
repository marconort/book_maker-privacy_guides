#!/usr/bin/env python3
"""
diff_content.py — Detecta cambios en upstream y marca los capítulos afectados.

1. Compara upstream/privacyguides.org (HEAD) con la última versión registrada
   en changelog/upstream-version.txt (o --prev-commit).
2. Genera changelog/last-diff.md con archivos nuevos, modificados, eliminados
   y renombrados.
3. Mapea cada archivo docs/... cambiado a su capítulo en src/ usando
   scripts/chapter_map.md.
4. Marca esos capítulos como `estado: pendiente-actualizar` en su frontmatter
   (sin tocar ultima-sync, que se actualiza al re-traducir).

Uso:
    python scripts/diff_content.py [--prev-commit <hash>] [--dry-run]
"""

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_DIR = ROOT / "upstream" / "privacyguides.org"
VERSION_FILE = ROOT / "changelog" / "upstream-version.txt"
REPORT_FILE = ROOT / "changelog" / "last-diff.md"
CHAPTER_MAP = ROOT / "scripts" / "chapter_map.md"
SRC = ROOT / "src"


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
            changes["renamed"].append((parts[1], parts[2]))
    return changes


def load_chapter_map() -> dict[str, str]:
    """Mapea 'docs/xxx.md' -> 'src/parte-XX/cap-YY.md' desde chapter_map.md."""
    mapping: dict[str, str] = {}
    for line in CHAPTER_MAP.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*`(docs/[^`]+)`\s*\|\s*`(src/[^`]+)`\s*\|", line)
        if m:
            mapping[m.group(1)] = m.group(2)
    return mapping


def affected_chapters(changes: dict[str, list[str]], mapping: dict[str, str]) -> dict[str, list[str]]:
    """Devuelve {'src/...': ['docs/...', ...]} con los capítulos afectados."""
    affected: dict[str, list[str]] = {}
    for kind in ("added", "modified", "deleted"):
        for f in changes[kind]:
            cap = mapping.get(f)
            if cap:
                affected.setdefault(cap, []).append(f"{kind}: {f}")
    for old, new in changes["renamed"]:
        cap = mapping.get(old) or mapping.get(new)
        if cap:
            affected.setdefault(cap, []).append(f"renamed: {old} -> {new}")
    return affected


def mark_chapter(src_rel: str, current_commit: str, dry_run: bool) -> bool:
    """Marca el capítulo como pendiente-actualizar. Devuelve True si cambió."""
    path = ROOT / src_rel
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    if "estado: pendiente-actualizar" in text:
        return False
    new = re.sub(
        r"estado:\s*traducido",
        f'estado: pendiente-actualizar  # detectado cambio upstream {current_commit[:8]}',
        text,
        count=1,
    )
    if new == text:
        return False
    if not dry_run:
        path.write_text(new, encoding="utf-8")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Detectar cambios en upstream")
    parser.add_argument("--prev-commit", default=None)
    parser.add_argument("--dry-run", action="store_true")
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
    mapping = load_chapter_map()
    affected = affected_chapters(changes, mapping)
    marked = 0
    for cap in sorted(affected):
        if mark_chapter(cap, current, args.dry_run):
            marked += 1

    lines = [
        f"# Diff upstream: `{prev[:8]}` → `{current[:8]}`",
        "",
        f"Fecha: {date.today().isoformat()}",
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
        f"## Archivos renombrados ({len(changes['renamed'])})",
        *[f"- `{o}` → `{n}`" for o, n in changes["renamed"]],
        "",
        f"## Capítulos del libro afectados ({len(affected)}, {marked} marcados como pendiente-actualizar)",
        *[f"- `{cap}` ← {', '.join(v)}" for cap, v in sorted(affected.items())],
        "",
    ]
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Informe: {REPORT_FILE}")
    print(f"  Nuevos: {len(changes['added'])}, Modificados: {len(changes['modified'])}, "
          f"Eliminados: {len(changes['deleted'])}, Capítulos afectados: {len(affected)} (marcados: {marked})")


if __name__ == "__main__":
    main()
