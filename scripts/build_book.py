#!/usr/bin/env python3
"""
build_book.py — Orquestador de generación del libro en todos los formatos.

Lee los archivos Markdown de src/ en orden (definido en src/book.yml)
y genera:
  - output/privacy-handbook.pdf   (Pandoc + XeLaTeX)
  - output/privacy-handbook.epub  (Pandoc)
  - output/html/                  (MkDocs Material)

Uso:
    python scripts/build_book.py [--format pdf|epub|html|all] [--validate]
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUTPUT = ROOT / "output"


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print(f"$ {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd or ROOT)
    if result.returncode != 0:
        print(f"❌ Error (código {result.returncode})", file=sys.stderr)
        sys.exit(result.returncode)


def build_pdf() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    md_files = sorted(SRC.rglob("*.md"))
    files_arg = [str(f.relative_to(ROOT)) for f in md_files]
    run([
        "pandoc", *files_arg,
        "-o", str(OUTPUT / "privacy-handbook.pdf"),
        "--pdf-engine=xelatex",
        "--toc", "--toc-depth=3",
        "--number-sections",
        "-V", "documentclass=report",
        "-V", "lang=es",
        "-V", "mainfont=DejaVu Serif",
        "-V", "sansfont=DejaVu Sans",
        "-V", "geometry:margin=2.5cm",
        "--metadata", "title=Privacy Handbook: Manual práctico de privacidad, anonimato y seguridad digital",
    ])
    print("✅ PDF generado: output/privacy-handbook.pdf")


def build_epub() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    md_files = sorted(SRC.rglob("*.md"))
    files_arg = [str(f.relative_to(ROOT)) for f in md_files]
    run([
        "pandoc", *files_arg,
        "-o", str(OUTPUT / "privacy-handbook.epub"),
        "--toc", "--toc-depth=3",
        "--metadata", "title=Privacy Handbook",
        "--metadata", "lang=es",
    ])
    print("✅ EPUB generado: output/privacy-handbook.epub")


def build_html() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    md_files = sorted(SRC.rglob("*.md"))
    files_arg = [str(f.relative_to(ROOT)) for f in md_files]
    run([
        "pandoc", *files_arg,
        "-o", str(OUTPUT / "html" / "index.html"),
        "--standalone",
        "--toc", "--toc-depth=3",
        "--metadata", "title=Privacy Handbook",
        "--metadata", "lang=es",
        "--css=assets/style.css",
    ])
    print("✅ HTML generado: output/html/index.html")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generar el libro en todos los formatos")
    parser.add_argument("--format", choices=["pdf", "epub", "html", "all"], default="all")
    args = parser.parse_args()

    if not any(SRC.rglob("*.md")):
        print("⚠️  No hay archivos .md en src/. Ejecuta primero la fase de recopilación.", file=sys.stderr)
        sys.exit(1)

    if args.format in ("pdf", "all"):
        build_pdf()
    if args.format in ("epub", "all"):
        build_epub()
    if args.format in ("html", "all"):
        build_html()


if __name__ == "__main__":
    main()
