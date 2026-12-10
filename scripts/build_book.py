#!/usr/bin/env python3
"""
build_book.py — Orquestador de generación del libro en todos los formatos.

Pipeline:
  1. Preprocesa src/ -> build/book.md (documento único limpio) y build/docs/ (páginas para MkDocs)
  2. PDF  : pandoc + WeasyPrint  -> output/privacy-handbook.pdf   (A4, sans-serif)
  2b. PDF impresa tradicional    -> output/privacy-handbook-print.pdf (serif, justificado, índice con páginas)
  3. EPUB : pandoc               -> output/privacy-handbook.epub
  4. HTML : MkDocs Material       -> output/html/
  5. MD   : copia de src/         -> output/markdown/

Uso:
    python scripts/build_book.py [--format pdf|pdf-print|epub|html|md|all]
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"
OUTPUT = ROOT / "output"
TEMPLATES = ROOT / "templates"
sys.path.insert(0, str(ROOT / "scripts" / "lib"))
import preprocess  # noqa: E402

TITLE = "Privacy Handbook"
SUBTITLE = "Manual práctico de privacidad, anonimato y seguridad digital"
AUTHOR = "Privacy Guides — traducción al castellano"
DATE = "2026-12-10"


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print(f"$ {' '.join(str(c) for c in cmd)}")
    result = subprocess.run([str(c) for c in cmd], cwd=cwd or ROOT)
    if result.returncode != 0:
        print(f"❌ Error (código {result.returncode})", file=sys.stderr)
        sys.exit(result.returncode)


def prepare() -> None:
    print("== Preprocesando fuentes ==")
    book = preprocess.build_book_md()
    docs = preprocess.build_mkdocs_docs()
    print(f"   build/book.md ({book.stat().st_size} bytes), {len(list(docs.rglob('*.md')))} páginas")


def build_pdf() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    run([
        "pandoc", BUILD / "book.md",
        "--standalone",
        "--toc", "--toc-depth=2",
        "--css", "templates/book.css",
        "--resource-path", f"{ROOT}:{BUILD}",
        "--metadata", f"title={TITLE}",
        "--metadata", f"subtitle={SUBTITLE}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", f"date={DATE}",
        "--metadata", "lang=es",
        "--metadata", "rights=CC BY-SA 4.0",
        "--pdf-engine=weasyprint",
        "-o", OUTPUT / "privacy-handbook.pdf",
    ])
    print("✅ PDF: output/privacy-handbook.pdf")


def build_pdf_print() -> None:
    """Edición impresa A5: pandoc -> HTML -> enlaces externos como notas a pie -> WeasyPrint."""
    OUTPUT.mkdir(parents=True, exist_ok=True)
    title = "Manual de privacidad"
    subtitle = "Guía práctica de anonimato y seguridad digital"
    html = subprocess.run([
        "pandoc", str(BUILD / "book.md"),
        "--standalone",
        "--toc", "--toc-depth=2",
        "--css", "templates/book-print.css",
        "--resource-path", f"{ROOT}:{BUILD}",
        "--metadata", f"title={title}",
        "--metadata", f"subtitle={subtitle}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", f"date={DATE}",
        "--metadata", "lang=es",
        "--metadata", "rights=CC BY-SA 4.0",
        "-t", "html",
    ], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    # WeasyPrint no admite float:footnote en pseudo-elementos: se inyecta un span
    # tras cada enlace externo para que la URL aparezca como nota a pie de página.
    html = re.sub(
        r'<a href="(https?://[^"]+)">(.*?)</a>',
        r'<a href="\1">\2</a><span class="fn">\1</span>',
        html,
    )
    html_path = BUILD / "book-print.html"
    html_path.write_text(html, encoding="utf-8")
    run([
        "weasyprint", str(html_path), str(OUTPUT / "privacy-handbook-print.pdf"),
        "--base-url", str(ROOT),
    ])
    print("✅ PDF edición impresa: output/privacy-handbook-print.pdf")


def build_epub() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    run([
        "pandoc", BUILD / "book.md",
        "--toc", "--toc-depth=2",
        "--metadata", f"title={TITLE}: {SUBTITLE}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", f"date={DATE}",
        "--metadata", "lang=es",
        "--metadata", "rights=CC BY-SA 4.0",
        "--epub-cover-image=assets/images/cover/portada.png",
        "--css", "templates/book.css",
        "--resource-path", f"{ROOT}:{BUILD}",
        "-o", OUTPUT / "privacy-handbook.epub",
    ])
    print("✅ EPUB: output/privacy-handbook.epub")


def write_mkdocs_yml() -> Path:
    """Genera build/mkdocs.yml con nav jerárquica por partes."""
    lines = [
        "site_name: Privacy Handbook",
        f"site_description: {SUBTITLE}",
        "site_author: Privacy Guides — traducción al castellano",
        "site_url: https://example.org/privacy-handbook/",
        "docs_dir: docs",
        "theme:",
        "  name: material",
        "  language: es",
        "  features:",
        "    - navigation.tabs",
        "    - navigation.sections",
        "    - navigation.expand",
        "    - toc.integrate",
        "    - content.code.copy",
        "  palette:",
        "    - scheme: default",
        "      primary: indigo",
        "      accent: indigo",
        "markdown_extensions:",
        "  - admonition",
        "  - pymdownx.details",
        "  - pymdownx.superfences",
        "  - tables",
        "  - attr_list",
        "  - md_in_html",
        "  - footnotes",
        "nav:",
        "  - Inicio: index.md",
    ]
    for etiqueta, path in preprocess.book_files():
        if etiqueta == "front":
            lines.append(f"  - {path.stem}: front/{path.name}")
        elif etiqueta == "back":
            lines.append(f"  - {path.stem}: back/{path.name}")
        else:
            parte = path.parent.name
            if not any(l.strip().startswith(f"- {parte}:") for l in lines):
                lines.append(f"  - {etiqueta}:")
            lines.append(f"    - {path.stem}: {path.relative_to(SRC)}")
    yml = BUILD / "mkdocs.yml"
    yml.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return yml


def build_html() -> None:
    yml = write_mkdocs_yml()
    run(["mkdocs", "build", "-f", yml, "-d", OUTPUT / "html", "--clean"], cwd=BUILD)
    print("✅ HTML: output/html/")


def build_md() -> None:
    dest = OUTPUT / "markdown"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(SRC, dest)
    print("✅ Markdown: output/markdown/")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", default="all", choices=["pdf", "pdf-print", "epub", "html", "md", "all"])
    args = ap.parse_args()
    prepare()
    if args.format in ("pdf", "all"):
        build_pdf()
    if args.format in ("pdf-print", "all"):
        build_pdf_print()
    if args.format in ("epub", "all"):
        build_epub()
    if args.format in ("html", "all"):
        build_html()
    if args.format in ("md", "all"):
        build_md()


if __name__ == "__main__":
    main()
