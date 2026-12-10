#!/usr/bin/env python3
"""
collect_content.py — Fase 4: Recopilación.

Copia los archivos Markdown de upstream/privacyguides.org/docs/ a src/
según el mapeo definido en scripts/chapter_map.md, y las imágenes de
upstream/privacyguides.org/docs/assets/ a assets/.

Genera archivos placeholder en src/ con metadatos que indican:
  - Archivo fuente original
  - Estado: [ ] pendiente de traducción

Uso:
    python scripts/collect_content.py [--dry-run]
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_DOCS = ROOT / "upstream" / "privacyguides.org" / "docs"
UPSTREAM_ASSETS = UPSTREAM_DOCS / "assets"
SRC = ROOT / "src"
ASSETS = ROOT / "assets"
CHAPTER_MAP = ROOT / "scripts" / "chapter_map.md"

# Mapeo explícito: archivo upstream → ruta destino en src/
# Basado en chapter_map.md
MAPPING: dict[str, str] = {
    # Parte I — Fundamentos
    "basics/why-privacy-matters.md": "parte-01-fundamentos/cap-01.md",
    "basics/threat-modeling.md": "parte-01-fundamentos/cap-02.md",
    "basics/common-threats.md": "parte-01-fundamentos/cap-03.md",
    "basics/common-misconceptions.md": "parte-01-fundamentos/cap-04.md",
    "basics/account-creation.md": "parte-01-fundamentos/cap-05.md",
    "basics/account-deletion.md": "parte-01-fundamentos/cap-06.md",
    # Parte II — Esenciales
    "basics/passwords-overview.md": "parte-02-esenciales/cap-07.md",
    "passwords.md": "parte-02-esenciales/cap-08.md",
    "basics/multi-factor-authentication.md": "parte-02-esenciales/cap-09.md",
    "multi-factor-authentication.md": "parte-02-esenciales/cap-09-anexo.md",
    "security-keys.md": "parte-02-esenciales/cap-10.md",
    "basics/hardware.md": "parte-02-esenciales/cap-11.md",
    "mobile-phones.md": "parte-02-esenciales/cap-11-anexo.md",
    "device-integrity.md": "parte-02-esenciales/cap-12.md",
    "basics/email-security.md": "parte-02-esenciales/cap-13.md",
    "email.md": "parte-02-esenciales/cap-14.md",
    "email-aliasing.md": "parte-02-esenciales/cap-15.md",
    "email-clients.md": "parte-02-esenciales/cap-16.md",
    "basics/vpn-overview.md": "parte-02-esenciales/cap-17.md",
    "vpn.md": "parte-02-esenciales/cap-17-anexo.md",
    # Parte III — Sistemas operativos
    "os/index.md": "parte-03-sistemas-operativos/cap-18.md",
    "os/windows/index.md": "parte-03-sistemas-operativos/cap-19.md",
    "os/windows/group-policies.md": "parte-03-sistemas-operativos/cap-19-anexo.md",
    "os/macos-overview.md": "parte-03-sistemas-operativos/cap-20.md",
    "os/linux-overview.md": "parte-03-sistemas-operativos/cap-21.md",
    "desktop.md": "parte-03-sistemas-operativos/cap-21-anexo.md",
    "os/android-overview.md": "parte-03-sistemas-operativos/cap-22.md",
    "android/index.md": "parte-03-sistemas-operativos/cap-23.md",
    "android/distributions.md": "parte-03-sistemas-operativos/cap-23-anexo-a.md",
    "android/general-apps.md": "parte-03-sistemas-operativos/cap-23-anexo-b.md",
    "android/obtaining-apps.md": "parte-03-sistemas-operativos/cap-23-anexo-c.md",
    "os/ios-overview.md": "parte-03-sistemas-operativos/cap-24.md",
    "os/qubes-overview.md": "parte-03-sistemas-operativos/cap-25.md",
    # Parte IV — Navegación y comunicación
    "tor.md": "parte-04-navegacion/cap-26.md",
    "advanced/tor-overview.md": "parte-04-navegacion/cap-26-anexo.md",
    "desktop-browsers.md": "parte-04-navegacion/cap-27.md",
    "mobile-browsers.md": "parte-04-navegacion/cap-28.md",
    "browser-extensions.md": "parte-04-navegacion/cap-29.md",
    "search-engines.md": "parte-04-navegacion/cap-30.md",
    "dns.md": "parte-04-navegacion/cap-31.md",
    "advanced/dns-overview.md": "parte-04-navegacion/cap-31-anexo.md",
    "real-time-communication.md": "parte-04-navegacion/cap-32.md",
    "social-networks.md": "parte-04-navegacion/cap-33.md",
    "advanced/communication-network-types.md": "parte-04-navegacion/cap-34.md",
    "alternative-networks.md": "parte-04-navegacion/cap-35.md",
    # Parte V — Servicios y proveedores
    "cloud.md": "parte-05-servicios/cap-36.md",
    "data-broker-removals.md": "parte-05-servicios/cap-37.md",
    "financial-services.md": "parte-05-servicios/cap-38.md",
    "cryptocurrency.md": "parte-05-servicios/cap-39.md",
    "photo-management.md": "parte-05-servicios/cap-40.md",
    "maps.md": "parte-05-servicios/cap-41.md",
    "news-aggregators.md": "parte-05-servicios/cap-42.md",
    "advanced/payments.md": "parte-05-servicios/cap-43.md",
    # Parte VI — Software
    "encryption.md": "parte-06-software/cap-44.md",
    "ai-chat.md": "parte-06-software/cap-45.md",
    "calendar.md": "parte-06-software/cap-46.md",
    "notebooks.md": "parte-06-software/cap-47.md",
    "office-suites.md": "parte-06-software/cap-48.md",
    "document-collaboration.md": "parte-06-software/cap-49.md",
    "file-sharing.md": "parte-06-software/cap-50.md",
    "pastebins.md": "parte-06-software/cap-51.md",
    "frontends.md": "parte-06-software/cap-52.md",
    "data-redaction.md": "parte-06-software/cap-53.md",
    "language-tools.md": "parte-06-software/cap-54.md",
    "health-and-wellness.md": "parte-06-software/cap-55.md",
    # Parte VII — Autoalojamiento
    "self-hosting/index.md": "parte-07-autoalojamiento/cap-56.md",
    "self-hosting/dns-filtering.md": "parte-07-autoalojamiento/cap-57.md",
    "self-hosting/email-servers.md": "parte-07-autoalojamiento/cap-58.md",
    "self-hosting/file-management.md": "parte-07-autoalojamiento/cap-59.md",
    # Parte VIII — Hardware y red
    "router.md": "parte-08-hardware-red/cap-60.md",
    # Parte IX — Activismo
    "activism/index.md": "parte-09-activismo/cap-61.md",
    "activism/toolbox/index.md": "parte-09-activismo/cap-62.md",
    "activism/legal/dpa-directory.md": "parte-09-activismo/cap-63.md",
    # Parte X — Sobre el proyecto
    "about/criteria.md": "parte-10-proyecto/cap-64.md",
    "about/donation-acceptance-policy.md": "parte-10-proyecto/cap-65.md",
    "about/executive-policy.md": "parte-10-proyecto/cap-65-anexo.md",
    "privacy.md": "parte-10-proyecto/cap-65-anexo-b.md",
    "about/notices.md": "parte-10-proyecto/cap-65-anexo-c.md",
    "CODE_OF_CONDUCT.md": "parte-10-proyecto/cap-66.md",
    "about.md": "parte-10-proyecto/cap-67.md",
    "about/contributors.md": "parte-10-proyecto/cap-67-anexo.md",
    "about/jobs.md": "parte-10-proyecto/cap-67-anexo-b.md",
    "about/services.md": "parte-10-proyecto/cap-67-anexo-c.md",
    "about/statistics.md": "parte-10-proyecto/cap-67-anexo-d.md",
}

# Tips de activismo (22 archivos) → se copian como anexos del cap-62
ACTIVISM_TIPS = [
    "tip-be-kind-to-people-but-be-relentless-with-institutions.md",
    "tip-be-mindful-of-accessibility.md",
    "tip-beware-of-privacy-snake-oil.md",
    "tip-consider-everyones-unique-situation.md",
    "tip-dont-stop-at-individual-solutions.md",
    "tip-engage-boosts-and-contribute.md",
    "tip-give-credit-where-credit-is-due.md",
    "tip-improve-your-social-media-and-build-resilient-communities.md",
    "tip-keep-in-mind-the-whole-landscape.md",
    "tip-keep-your-posts-and-community-inclusive.md",
    "tip-know-your-privacy-laws.md",
    "tip-level-up-assemble-and-organize.md",
    "tip-lift-your-allies-up.md",
    "tip-make-it-cute.md",
    "tip-migrate-outside-the-surveillance-ecosystem.md",
    "tip-protect-your-allies.md",
    "tip-refuse-to-participate.md",
    "tip-report-privacy-violations.md",
    "tip-small-actions-matter.md",
    "tip-start-alliances-not-wars.md",
    "tip-stay-true-to-your-principles.md",
    "tip-support-your-privacy-comrades.md",
    "tip-take-time-to-rest.md",
    "tip-value-allies-with-complementary-expertise.md",
    "tip-welcome-beginners.md",
]

HEADER_TEMPLATE = """---
fuente: "upstream/privacyguides.org/docs/{source}"
estado: pendiente-traducir
ultima-sync: "{commit}"
---

"""


def get_commit() -> str:
    import subprocess
    result = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        capture_output=True, text=True,
        cwd=UPSTREAM_DOCS.parent,
    )
    return result.stdout.strip() if result.returncode == 0 else "desconocido"


def collect(dry_run: bool = False) -> None:
    if not UPSTREAM_DOCS.exists():
        print(f"❌ No existe {UPSTREAM_DOCS}. Ejecuta primero: python scripts/fetch_upstream.py", file=sys.stderr)
        sys.exit(1)

    commit = get_commit()
    copied = 0
    missing = []

    for source_rel, dest_rel in MAPPING.items():
        src_file = UPSTREAM_DOCS / source_rel
        dest_file = SRC / dest_rel

        if not src_file.exists():
            missing.append(source_rel)
            continue

        if dry_run:
            print(f"[dry-run] {source_rel} → src/{dest_rel}")
            copied += 1
            continue

        dest_file.parent.mkdir(parents=True, exist_ok=True)
        content = src_file.read_text()
        header = HEADER_TEMPLATE.format(source=source_rel, commit=commit)
        dest_file.write_text(header + content)
        copied += 1

    # Tips de activismo como anexos del cap-62
    for i, tip in enumerate(ACTIVISM_TIPS, 1):
        src_file = UPSTREAM_DOCS / "activism" / "toolbox" / tip
        dest_file = SRC / "parte-09-activismo" / f"cap-62-anexo-{i:02d}.md"
        if not src_file.exists():
            missing.append(f"activism/toolbox/{tip}")
            continue
        if dry_run:
            print(f"[dry-run] activism/toolbox/{tip} → src/parte-09-activismo/cap-62-anexo-{i:02d}.md")
            copied += 1
            continue
        dest_file.parent.mkdir(parents=True, exist_ok=True)
        content = src_file.read_text()
        header = HEADER_TEMPLATE.format(source=f"activism/toolbox/{tip}", commit=commit)
        dest_file.write_text(header + content)
        copied += 1

    # Copiar imágenes
    img_count = 0
    if UPSTREAM_ASSETS.exists():
        if not dry_run:
            if ASSETS.exists():
                shutil.rmtree(ASSETS)
            shutil.copytree(UPSTREAM_ASSETS, ASSETS)
            img_count = sum(1 for _ in ASSETS.rglob("*") if _.is_file())
        else:
            img_count = sum(1 for _ in UPSTREAM_ASSETS.rglob("*") if _.is_file())
            print(f"[dry-run] Copiar {img_count} archivos de imágenes a assets/")

    print(f"\n✅ Recopilados {copied} archivos Markdown → src/")
    print(f"✅ Copiadas {img_count} imágenes → assets/")
    if missing:
        print(f"⚠️  {len(missing)} archivos no encontrados:")
        for m in missing:
            print(f"   - {m}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Recopilar contenido de upstream a src/")
    parser.add_argument("--dry-run", action="store_true", help="Mostrar qué se copiaría sin copiar")
    args = parser.parse_args()
    collect(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
