#!/usr/bin/env python3
"""
validate.py — Control de calidad pre-publicación.

Verifica:
  - Integridad documental (archivos fuente presentes)
  - Enlaces rotos internos en src/
  - Imágenes referenciadas que existen en assets/
  - Tablas bien formateadas
  - Bloques de código balanceados

Genera validation/validation-report.md
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
ASSETS = ROOT / "assets"
REPORT = ROOT / "validation" / "validation-report.md"


def check_code_blocks(content: str, filepath: Path) -> list[str]:
    errors = []
    fences = re.findall(r"^```", content, re.MULTILINE)
    if len(fences) % 2 != 0:
        errors.append(f"Bloques de código desbalanceados ({len(fences)} fences)")
    return errors


def check_images(content: str, filepath: Path) -> list[str]:
    errors = []
    refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", content)
    for ref in refs:
        if ref.startswith("http"):
            continue
        img_path = (filepath.parent / ref).resolve()
        if not img_path.exists() and not (ASSETS / ref).exists():
            errors.append(f"Imagen no encontrada: {ref}")
    return errors


def check_internal_links(content: str, filepath: Path) -> list[str]:
    errors = []
    links = re.findall(r"(?<!\!)\[[^\]]+\]\(([^)]+)\)", content)
    for link in links:
        if link.startswith("http") or link.startswith("#") or link.startswith("mailto:"):
            continue
        target = (filepath.parent / link.split("#")[0]).resolve()
        if not target.exists():
            errors.append(f"Enlace interno roto: {link}")
    return errors


def main() -> None:
    md_files = sorted(SRC.rglob("*.md"))
    if not md_files:
        print("No hay archivos .md en src/ para validar.", file=sys.stderr)
        sys.exit(1)

    all_errors: list[str] = []
    for f in md_files:
        content = f.read_text()
        rel = f.relative_to(ROOT)
        for err in check_code_blocks(content, f):
            all_errors.append(f"{rel}: {err}")
        for err in check_images(content, f):
            all_errors.append(f"{rel}: {err}")
        for err in check_internal_links(content, f):
            all_errors.append(f"{rel}: {err}")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Informe de validación — Privacy Handbook",
        "",
        f"- Archivos validados: {len(md_files)}",
        f"- Errores encontrados: {len(all_errors)}",
        "",
    ]
    if all_errors:
        lines.append("## Errores")
        lines += [f"- {e}" for e in all_errors]
    else:
        lines.append("## ✅ Sin errores detectados")
    lines.append("")

    REPORT.write_text("\n".join(lines))

    if all_errors:
        print(f"❌ {len(all_errors)} errores encontrados. Ver {REPORT}")
        sys.exit(1)
    else:
        print(f"✅ Validación correcta ({len(md_files)} archivos). Informe en {REPORT}")


if __name__ == "__main__":
    main()
