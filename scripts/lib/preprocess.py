#!/usr/bin/env python3
"""
preprocess.py — Preprocesado de los capítulos del libro.

Transforma los archivos Markdown de src/ (con doble frontmatter y
sintaxis MkDocs) en un documento único limpio (build/book.md) listo para
Pandoc/WeasyPrint/EPUB, y en páginas individuales limpias (build/docs/)
para MkDocs.

Transformaciones:
  - Elimina los frontmatters y extrae el título del capítulo.
  - Inserta H1 de «Parte X» y «Capítulo N — Título» con ids explícitos.
  - Convierte admonitions MkDocs (<div class="admonition ...">) y
    <details> en divs semánticos de Pandoc (::: {.admonition ...}).
  - Elimina iconos (:material-...:), <style>, <button>, atributos { ... }.
  - Normaliza rutas de imágenes a assets/... y enlaces internos cap-*.md.
"""

import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"

PARTES = [
    ("parte-01-fundamentos", "Parte I — Fundamentos de privacidad y seguridad"),
    ("parte-02-esenciales", "Parte II — Esenciales tecnológicos"),
    ("parte-03-sistemas-operativos", "Parte III — Sistemas operativos"),
    ("parte-04-navegacion", "Parte IV — Navegación anónima y comunicación"),
    ("parte-05-servicios", "Parte V — Servicios y proveedores recomendados"),
    ("parte-06-software", "Parte VI — Software recomendado"),
    ("parte-07-autoalojamiento", "Parte VII — Autoalojamiento"),
    ("parte-08-hardware-red", "Parte VIII — Hardware y red local"),
    ("parte-09-activismo", "Parte IX — Activismo digital"),
    ("parte-10-proyecto", "Parte X — Sobre el proyecto"),
]

FRONT = ["01-creditos.md", "02-licencia.md", "03-prologo.md"]  # la portada la generan los metadatos de Pandoc
BACK = ["98-referencias.md", "99-historial.md", "glosario.md"]


def slug(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"[\s_]+", "-", text).strip("-")


def slug_mkdocs(text: str) -> str:
    """Slug al estilo MkDocs: sin acentos, minúsculas, espacios -> guiones."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"[\s_]+", "-", text).strip("-")


def add_header_ids(body: str) -> str:
    """Añade {#id} explícito (estilo MkDocs) a los encabezados que no lo tengan."""
    def _fix(m):
        hashes, text, attrs = m.group(1), m.group(2), m.group(3)
        if attrs and "#" in attrs:
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", text)
        return f"{hashes} {text} {{#{slug_mkdocs(plain)}}}"
    return re.sub(r"^(#{1,6})\s+(.+?)\s*(\{[^}]*\})?\s*$", _fix, body, flags=re.MULTILINE)


def split_frontmatters(text: str):
    """Separa los bloques --- ... --- iniciales del cuerpo. Devuelve (lista_meta, body)."""
    metas = []
    rest = text.lstrip("\n")
    while rest.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", rest, flags=re.DOTALL)
        if not m:
            break
        metas.append(m.group(1))
        rest = rest[m.end():]
    return metas, rest


def meta_value(meta: str, keys=("title", "titulo")) -> str | None:
    for line in meta.splitlines():
        m = re.match(rf"^(?:{'|'.join(keys)})\s*:\s*[\"']?(.*?)[\"']?\s*$", line)
        if m:
            return m.group(1)
    return None


def chapter_sort_key(path: Path):
    name = path.stem
    m = re.match(r"cap-(\d+)(?:-anexo(?:-([0-9a-d]+))?)?$", name)
    num = int(m.group(1))
    anexo = 1 if m.group(2) else 0
    suf = m.group(2) or ""
    return (num, anexo, suf)


def book_files() -> list[tuple[str, Path]]:
    """Devuelve [(etiqueta, path)] en orden de libro."""
    out = [("front", SRC / "front" / f) for f in FRONT]
    for parte_dir, parte_titulo in PARTES:
        files = sorted((SRC / parte_dir).glob("cap-*.md"), key=chapter_sort_key)
        for f in files:
            out.append((parte_titulo, f))
    for f in BACK:
        p = SRC / "back" / f
        if p.exists():
            out.append(("back", p))
    return out


def html_tables_to_pipe(body: str) -> str:
    """Convierte bloques <table> HTML en tablas pipe de Markdown."""
    def _cell(c: str) -> str:
        c = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r"[\2](\1)", c, flags=re.DOTALL)
        c = re.sub(r"<br\s*/?>", " ", c)
        c = re.sub(r"<[^>]+>", "", c)
        c = (c.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
              .replace("&quot;", '"').replace("&#39;", "'"))
        return " ".join(c.split()).replace("|", "\\|")

    def _convert(m: re.Match) -> str:
        tbl = m.group(0)
        rows = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", tbl, flags=re.DOTALL):
            cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, flags=re.DOTALL)
            if cells:
                rows.append([_cell(c) for c in cells])
        if not rows:
            return tbl
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        lines = []
        for i, r in enumerate(rows):
            lines.append("| " + " | ".join(r) + " |")
            if i == 0:
                lines.append("|" + "|".join(["---"] * ncol) + "|")
        return "\n" + "\n".join(lines) + "\n"

    return re.sub(r"(?ms)^[ \t]*<table\b.*?</table>[ \t]*$", _convert, body)


def convert_html_blocks(body: str) -> str:
    """Convierte admonitions/details MkDocs en divs pandoc y limpia HTML decorativo."""
    # Quitar comentarios HTML
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    # Quitar bloques <style>
    body = re.sub(r"<style>.*?</style>", "", body, flags=re.DOTALL)
    # Quitar botones
    body = re.sub(r"<button[^>]*>.*?</button>", "", body, flags=re.DOTALL)
    # Quitar enlaces envolventes a otros capítulos (se conserva el contenido)
    body = re.sub(r'<a href="cap-[^"]+\.md[^"]*">(.*?)</a>', r"\1", body, flags=re.DOTALL)
    # Tablas HTML -> tablas pipe de pandoc (con enlaces como markdown)
    body = html_tables_to_pipe(body)
    # admonition-title (con o sin clases extra)
    body = re.sub(r'<p class="admonition-title[^"]*">(.*?)</p>', r"**\1**", body, flags=re.DOTALL)
    # <small> en línea propia -> bloque div; en línea -> quitar etiquetas
    body = re.sub(r"(?m)^<small>(.*?)</small>\s*$", lambda m: f"::: {{.small}}\n{m.group(1)}\n:::", body, flags=re.DOTALL)
    body = body.replace("<small>", "").replace("</small>", "")

    # Procesar divs y details con pila para emparejar cierres
    tokens = re.split(r"(<div\b[^>]*>|</div>|<section\b[^>]*>|</section>|<details\b[^>]*>|</details>|<summary>.*?</summary>)", body, flags=re.DOTALL)
    out = []
    stack = []  # (kind,Pandoc)
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok is None:
            i += 1
            continue
        m_open_div = re.match(r'<(?:div|section) class="([^"]*)"[^>]*>', tok)
        m_open_bare = re.match(r"<div\s+markdown\s*>", tok)
        m_close = tok in ("</div>", "</section>")
        m_open_det = re.match(r'<details class="([^"]*)"[^>]*>', tok)
        m_sum = re.match(r"<summary>(.*?)</summary>", tok, flags=re.DOTALL)
        if m_open_bare:
            out.append("")
            stack.append(("html", False))
        elif m_open_div:
            cls = m_open_div.group(1)
            if "admonition" in cls:
                tipo = [c for c in cls.split() if c != "admonition" and c not in ("inline", "end")][0] if any(c not in ("admonition", "inline", "end") for c in cls.split()) else "note"
                out.append(f"::: {{.admonition .{tipo}}}")
                stack.append(("html", True))
            elif "grid" in cls:
                out.append("::: {.grid}")
                stack.append(("html", True))
            elif cls.strip() == "":
                out.append("")
                stack.append(("html", False))
            else:
                out.append(f"::: {{.{slug(cls)}}}")
                stack.append(("html", True))
        elif m_close:
            if stack and stack[-1][0] == "html":
                if stack[-1][1]:
                    out.append(":::")
                stack.pop()
            else:
                out.append("")
        elif m_open_det:
            cls = m_open_det.group(1)
            out.append(f"::: {{.details .{slug(cls)}}}")
            stack.append(("details", True))
            # el summary siguiente se convertirá en negrita
        elif tok == "</details>":
            if stack and stack[-1][0] == "details":
                out.append(":::")
                stack.pop()
            else:
                out.append("")
        elif m_sum:
            out.append(f"**{m_sum.group(1).strip()}**")
        else:
            out.append(tok)
        i += 1
    # cerrar pilas pendientes
    while stack:
        out.append(":::")
        stack.pop()
    return "".join(out)


def clean_body(body: str, titulo: str) -> str:
    # Iconos tipo :material-...: :octicons-...: -> fuera
    body = re.sub(r":[a-z][a-z0-9-]*-[a-z0-9-]+:\s*", "", body)
    # «Sigue leyendo» huérfano (el enlace envolvente ya se eliminó) -> fuera
    body = re.sub(r"(?m)^\s*Sigue leyendo(?:\s*\{[^{}]*\})?\s*$\n?", "", body)
    # Líneas que solo contienen atributos sueltos { ... } -> fuera
    body = re.sub(r"(?m)^\s*\{[^{}]*\}\s*$\n?", "", body)
    # Spans sueltos rompen el parseo markdown de pandoc -> fuera
    body = re.sub(r"</?span[^>]*>", "", body)
    # Atributos mkdocs sueltos { ... } tras imágenes/enlaces (conservar los de
    # divs pandoc ::: {.clase} y los ids {#...} de los encabezados)
    body = re.sub(r"(\]|\))\s*\{[^{}]*\}", r"\1", body)
    # Resto de atributos sueltos { ... } (tablas, iconos, tarjetas) -> fuera,
    # excepto los de los fences ::: {...} y los ids {#...}
    body = re.sub(
        r"(?<!::: )\{([^{}]*)\}",
        lambda m: m.group(0) if m.group(1).startswith("#") else "",
        body,
    )
    # ==mark== -> negrita
    body = re.sub(r"==(.+?)==", r"**\1**", body, flags=re.DOTALL)
    # Normalizar rutas de imágenes
    body = body.replace("](../../assets/", "](assets/").replace("](../assets/", "](assets/")
    # Eliminar imágenes de marca que no existen en assets/brand/
    body = re.sub(r"!\[[^\]]*\]\(assets/brand/[^)]+\)\s*", "", body)
    # Enlaces internos a capítulos: cap-XX.md#ancla -> #ancla ; cap-XX.md -> #cap-xx
    body = re.sub(r"\]\((cap-\d+(?:-anexo(?:-[0-9a-d]+)?)?\.md)#([^)]+)\)", r"](#\2)", body)
    body = re.sub(r"\]\((cap-\d+(?:-anexo(?:-[0-9a-d]+)?)?\.md)\)", lambda m: f"](#{m.group(1).replace('.md','')})", body)
    # Enlaces a rutas upstream conocidas -> capítulo del libro
    RUTA_CAP = {
        "passwords-overview.md": "cap-07", "passwords.md": "cap-08",
        "multi-factor-authentication.md": "cap-09-anexo", "security-keys.md": "cap-10",
        "email.md": "cap-14", "email-aliasing.md": "cap-15", "email-clients.md": "cap-16",
        "vpn.md": "cap-17-anexo", "desktop.md": "cap-21-anexo",
        "tor.md": "cap-26", "advanced/tor-overview.md": "cap-26-anexo",
        "real-time-communication.md": "cap-32", "social-networks.md": "cap-33",
        "advanced/dns-overview.md": "cap-31-anexo", "encryption.md": "cap-44",
        "cryptocurrency.md": "cap-39",
    }
    def _ruta(m):
        ruta, ancla = m.group(2), m.group(3)
        if ruta in ("tools.md",):
            return "](https://www.privacyguides.org/en/tools/" + (f"#{ancla}" if ancla else "") + ")"
        if ruta == "about/donate.md":
            return "](https://www.privacyguides.org/en/about/)"
        if ruta == "about/privacytools.md":
            return "](https://en.wikipedia.org/wiki/PrivacyTools)"
        cap = RUTA_CAP.get(ruta)
        if cap:
            return f"](#{ancla})" if ancla else f"](#{cap})"
        return f"](https://www.privacyguides.org/en/docs/{ruta}" + (f"#{ancla}" if ancla else "") + ")"
    body = re.sub(r"\]\((?:\.\./)+(basics/)?([a-z0-9/_-]+\.md)(?:#([^)]+))?\)", _ruta, body)
    return body


def process_chapter(path: Path, parte_titulo: str | None) -> tuple[str, str]:
    """Devuelve (markdown limpio con H1, titulo)."""
    text = path.read_text(encoding="utf-8")
    metas, body = split_frontmatters(text)
    titulo = None
    for meta in metas:
        titulo = meta_value(meta) or titulo
    if not titulo:
        titulo = path.stem
    # Normalizar fences indentados (dentro de listas) -> sin indentar, para que pandoc los cierre bien
    body = re.sub(r"(?m)^\s+(`{3,}|~{3,})\s*$", r"\1", body)
    # Proteger bloques de código (fences) de la conversión HTML
    fences = []
    def _stash(m):
        fences.append(m.group(0))
        return f"\n@@FENCE{len(fences)-1}@@\n"
    body = re.sub(r"```.*?```", _stash, body, flags=re.DOTALL)
    body = convert_html_blocks(body)
    body = clean_body(body, titulo)
    body = add_header_ids(body)
    # Fences ::: indentados (dentro de listas) -> columna 0 para que pandoc los parsee
    body = re.sub(r"(?m)^[ \t]+(:::+.*)$", r"\1", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip("\n")
    # Restaurar bloques de código
    def _restore(m):
        return fences[int(m.group(1))]
    body = re.sub(r"@@FENCE(\d+)@@", _restore, body)
    return body, titulo


def chapter_heading(path: Path, titulo: str) -> str:
    name = path.stem
    m = re.match(r"cap-(\d+)(?:-anexo(?:-([0-9a-d]+))?)?$", name)
    num = int(m.group(1))
    if m.group(2):
        suf = m.group(2)
        suf_txt = f" {suf.upper()}" if suf.isalpha() else f" {suf}"
        return f"# Anexo {num}{suf_txt} — {titulo} {{#cap-{name.removeprefix('cap-')}}}\n"
    return f"# Capítulo {num} — {titulo} {{#cap-{name.removeprefix('cap-')}}}\n"


def build_book_md() -> Path:
    """Genera build/book.md: documento único ordenado."""
    BUILD.mkdir(exist_ok=True)
    parts = []
    last_parte = None
    for etiqueta, path in book_files():
        if etiqueta in ("front", "back"):
            body, _ = process_chapter(path, None)
            m = re.match(r"^#\s+(.+?)\s*(?:\{#[^}]+\})?\s*\n", body)
            if m:
                titulo = m.group(1)
                body = body[m.end():]
            else:
                titulo = re.sub(r"^\d+-", "", path.stem)
            pref = "front" if etiqueta == "front" else "back"
            parts.append(f"# {titulo} {{#{pref}-{path.stem}}}\n\n{body}")
            continue
        if etiqueta != last_parte:
            parts.append(f"# {etiqueta} {{#parte-{slug(etiqueta.split('—')[0].strip())}}}\n")
            last_parte = etiqueta
        body, titulo = process_chapter(path, etiqueta)
        heading = chapter_heading(path, titulo)
        parts.append(f"{heading}\n{body}")
    out = BUILD / "book.md"
    out.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    return out


def build_mkdocs_docs() -> Path:
    """Genera build/docs/ con páginas limpias para MkDocs (con frontmatter title)."""
    docs = BUILD / "docs"
    if docs.exists():
        shutil.rmtree(docs)
    docs.mkdir(parents=True)
    (docs / "index.md").write_text(
        "---\ntitle: Inicio\n---\n\n# Privacy Handbook\n\n"
        "*Manual práctico de privacidad, anonimato y seguridad digital.*\n\n"
        "Traducción al castellano de [Privacy Guides](https://www.privacyguides.org) "
        "(commit `b8fe881`).\n\n"
        "Usa el menú lateral para navegar por las diez partes del libro, o el buscador "
        "para encontrar un tema concreto.\n",
        encoding="utf-8",
    )
    last_parte = None
    for etiqueta, path in book_files():
        if etiqueta in ("front", "back"):
            continue
        body, titulo = process_chapter(path, etiqueta)
        # quitar el H1 inicial del cuerpo si lo hubiera; mkdocs usa el título del frontmatter
        rel = path.relative_to(SRC)
        dest = docs / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f"---\ntitle: \"{titulo}\"\n---\n\n{body}\n", encoding="utf-8")
    return docs


if __name__ == "__main__":
    book = build_book_md()
    print(f"✅ build/book.md generado ({book.stat().st_size} bytes)")
    docs = build_mkdocs_docs()
    n = len(list(docs.rglob('*.md')))
    print(f"✅ build/docs/ generado ({n} páginas)")
