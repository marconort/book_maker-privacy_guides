#!/usr/bin/env python3
"""
validate.py — Control de calidad pre-publicación del Privacy Handbook.

Verifica:
  1. Traducción: todos los archivos de src/ tienen estado: traducido
  2. build/book.md: enlaces internos (#ancla) resueltos, imágenes existentes
  3. Formatos de salida presentes en output/ (pdf, epub, html, markdown)
  4. Front/back matter presentes

Genera validation/validation-report.md
"""

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"
OUTPUT = ROOT / "output"
ASSETS = ROOT / "assets"
REPORT = ROOT / "validation" / "validation-report.md"

errors: list[str] = []
oks: list[str] = []


def check_translations() -> None:
    files = sorted(SRC.rglob("*.md"))
    pendientes = [f for f in files if "estado: pendiente-traducir" in f.read_text(encoding="utf-8")]
    oks.append(f"Archivos fuente: {len(files)}; pendientes de traducir: {len(pendientes)}")
    for f in pendientes:
        errors.append(f"Pendiente de traducir: {f.relative_to(ROOT)}")


def check_book_md() -> None:
    book = BUILD / "book.md"
    if not book.exists():
        errors.append("No existe build/book.md — ejecuta scripts/build_book.py primero")
        return
    content = book.read_text(encoding="utf-8")
    ids = set(re.findall(r"\{#([a-z0-9-]+)\}", content)) | set(re.findall(r'id="([a-z0-9-]+)"', content))
    # anclas automáticas de pandoc para encabezados (simplificado: slug del texto)
    headers = re.findall(r"^#{1,4}\s+(.+?)\s*(?:\{#[^}]+\})?\s*$", content, flags=re.MULTILINE)
    for h in headers:
        slug = re.sub(r"[^\w\s-]", "", h.lower(), flags=re.UNICODE)
        ids.add(re.sub(r"[\s_]+", "-", slug).strip("-"))
    for link in re.findall(r"(?<!\!)\[[^\]]+\]\(#([^)]+)\)", content):
        if link.startswith("/"):
            continue  # rutas del portal de membresía (externas)
        if link not in ids:
            errors.append(f"build/book.md: ancla interna no resuelta: #{link}")
    oks.append(f"build/book.md: {len(content)} caracteres, {len(ids)} anclas definidas")
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", content):
        if img.startswith("http"):
            continue
        if not (ROOT / img.split("#")[0]).exists():
            errors.append(f"build/book.md: imagen no encontrada: {img}")
    fences = len(re.findall(r"^```", content, flags=re.MULTILINE))
    if fences % 2 != 0:
        errors.append(f"build/book.md: bloques de código desbalanceados ({fences})")
    else:
        oks.append(f"Bloques de código balanceados ({fences} fences)")


def check_outputs() -> None:
    for name, desc in [
        ("privacy-handbook.pdf", "PDF"),
        ("privacy-handbook.epub", "EPUB"),
        ("html/index.html", "HTML"),
        ("markdown", "Markdown"),
    ]:
        p = OUTPUT / name
        if p.exists():
            size = p.stat().st_size if p.is_file() else sum(f.stat().st_size for f in p.rglob("*") if f.is_file())
            oks.append(f"Salida {desc}: {name} ({size/1e6:.1f} MB)")
        else:
            errors.append(f"Falta salida: output/{name}")


def check_matter() -> None:
    for f in ["src/front/01-creditos.md", "src/front/02-licencia.md", "src/front/03-prologo.md",
              "src/back/glosario.md", "src/back/98-referencias.md", "src/back/99-historial.md"]:
        if (ROOT / f).exists():
            oks.append(f"Presente: {f}")
        else:
            errors.append(f"Falta: {f}")


def main() -> None:
    check_translations()
    check_matter()
    check_book_md()
    check_outputs()
    REPORT.parent.mkdir(exist_ok=True)
    lines = [
        "# Informe de validación — Privacy Handbook",
        "",
        f"Fecha: {date.today().isoformat()}",
        "",
        "## Resumen",
        "",
        f"- ✅ Comprobaciones superadas: {len(oks)}",
        f"- ❌ Errores: {len(errors)}",
        "",
        "## Detalle OK",
        "",
    ]
    lines += [f"- {o}" for o in oks]
    lines += ["", "## Errores", ""]
    lines += [f"- {e}" for e in errors] if errors else ["- Ninguno"]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ OK: {len(oks)} | ❌ errores: {len(errors)} -> validation/validation-report.md")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
