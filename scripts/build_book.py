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


def strip_literal_fences(html: str) -> str:
    """Elimina párrafos <p>::: ...</p> que pandoc no pudo parsear como divs."""
    return re.sub(r"(?s)<p>:::.*?</p>\n?", "", html)


def tag_small_images(html: str) -> str:
    """Etiqueta como class="logo"/"icono" los logos e iconos y convierte las
    figuras de logo en párrafos en línea (no ocupan una línea propia)."""
    def _tag_img(m: re.Match) -> str:
        attrs = m.group(1).rstrip()
        selfclose = attrs.endswith("/")
        if selfclose:
            attrs = attrs[:-1].rstrip()
        if 'class="' in attrs:
            return m.group(0)
        low = attrs.lower()
        if "logo" in low:
            cls = "logo"
        elif "icon" in low or "/icons/" in low:
            cls = "icono"
        else:
            return m.group(0)
        attrs += f' class="{cls}"'
        return f"<img{attrs} />" if selfclose else f"<img{attrs}>"
    html = re.sub(r"<img([^>]*)>", _tag_img, html)
    cls = r'(?:logo|icono)[^"]*'
    html = re.sub(
        rf'(?s)<figure>\s*(<img[^>]*class="{cls}"[^>]*/>)\s*(<figcaption[^>]*>.*?</figcaption>)?\s*</figure>',
        lambda m: f'<p class="logo-inline">{m.group(1)}{m.group(2) or ""}</p>',
        html)
    return html


def pandoc_to_html(css: str | None, meta: list[tuple[str, str]]) -> str:
    cmd = [
        "pandoc", str(BUILD / "book.md"),
        "--standalone", "--toc", "--toc-depth=2",
        "--resource-path", f"{ROOT}:{BUILD}",
        "--metadata", "lang=es",
        "-t", "html",
    ]
    if css:
        cmd += ["--css", css]
    for k, v in meta:
        cmd += ["--metadata", f"{k}={v}"]
    html = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    html = strip_literal_fences(html)
    return tag_small_images(html)


def build_pdf() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    html = pandoc_to_html("templates/book.css", [
        ("title", TITLE), ("subtitle", SUBTITLE), ("author", AUTHOR),
        ("date", DATE), ("rights", "CC BY-SA 4.0"),
    ])
    html_path = BUILD / "book.html"
    html_path.write_text(html, encoding="utf-8")
    run([
        "weasyprint", str(html_path), str(OUTPUT / "privacy-handbook.pdf"),
        "--base-url", str(ROOT),
    ])
    print("✅ PDF: output/privacy-handbook.pdf")


def build_pdf_print() -> None:
    """Edición impresa A5: pandoc -> HTML -> enlaces externos como notas a pie -> WeasyPrint."""
    OUTPUT.mkdir(parents=True, exist_ok=True)
    title = "Manual de privacidad"
    subtitle = "Guía práctica de anonimato y seguridad digital"
    html = pandoc_to_html("templates/book-print.css", [
        ("title", title), ("subtitle", subtitle), ("author", AUTHOR),
        ("date", DATE), ("rights", "CC BY-SA 4.0"),
    ])
    # WeasyPrint no admite float:footnote en pseudo-elementos: se inyecta un span
    # tras cada enlace externo para que la URL aparezca como nota a pie de página.
    html = re.sub(
        r'<a href="(https?://[^"]+)">(.*?)</a>',
        r'<a href="\1">\2</a><span class="fn">\1</span>',
        html,
    )
    # Las casillas de las listas de tareas se sustituyen por el punto de viñeta
    # que ya dibuja el CSS (ul li::before).
    html = re.sub(r'<input type="checkbox"[^>]*/>', "", html)
    html_path = BUILD / "book-print.html"
    html_path.write_text(html, encoding="utf-8")
    tmp_pdf = BUILD / "book-print-pass1.pdf"
    run([
        "weasyprint", str(html_path), str(tmp_pdf),
        "--base-url", str(ROOT),
    ])
    html = idem_repeated_links(html, tmp_pdf)
    html_path.write_text(html, encoding="utf-8")
    run([
        "weasyprint", str(html_path), str(OUTPUT / "privacy-handbook-print.pdf"),
        "--base-url", str(ROOT),
    ])
    print("✅ PDF edición impresa: output/privacy-handbook-print.pdf")


def idem_repeated_links(html: str, pass1_pdf: Path) -> str:
    """Sustituye por «Ídem» la URL de toda nota a pie repetida en la misma página.

    Estrategia en dos pasos: del PDF de la primera pasada se extrae, página a
    página, el orden de las notas (número de nota + URL); como el orden de las
    notas coincide con el orden de los <span class="fn"> en el HTML, se puede
    recorrer ambos en paralelo y marcar las repeticiones dentro de cada página.
    """
    txt = subprocess.run(
        ["pdftotext", str(pass1_pdf), "-"], capture_output=True, text=True, check=True
    ).stdout
    page_urls: list[list[str]] = []
    for page_txt in txt.split("\f"):
        items = [
            (int(m.group(1)), m.group(2))
            for m in re.finditer(r"(?m)^\s*(\d+)\.\s+(https?://\S+)", page_txt)
        ]
        items.sort()
        page_urls.append([u for _, u in items])
    flat = [(pi, u) for pi, urls in enumerate(page_urls) for u in urls]
    spans = list(re.finditer(r'<span class="fn">(https?://[^<]+)</span>', html))
    if len(flat) != len(spans):
        print(f"   ⚠ Ídem omitido: {len(flat)} notas en PDF vs {len(spans)} enlaces en HTML")
        return html
    seen: dict[int, set[str]] = {}
    out: list[str] = []
    last = 0
    for (pi, url), m in zip(flat, spans):
        if url in seen.setdefault(pi, set()):
            out.append(html[last:m.start()])
            out.append('<span class="fn">Ídem</span>')
            last = m.end()
        seen[pi].add(url)
    out.append(html[last:])
    return "".join(out)


def build_epub() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    html = pandoc_to_html("templates/book.css", [
        ("title", f"{TITLE}: {SUBTITLE}"), ("author", AUTHOR),
        ("date", DATE), ("rights", "CC BY-SA 4.0"),
    ])
    html_path = BUILD / "book-epub.html"
    html_path.write_text(html, encoding="utf-8")
    run([
        "pandoc", str(html_path),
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
        "extra_css:",
        "  - stylesheets/extra.css",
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
    css_dir = BUILD / "docs" / "stylesheets"
    css_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "templates" / "web-extra.css", css_dir / "extra.css")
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
