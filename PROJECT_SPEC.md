# PROJECT_SPEC — Privacy Handbook

**Título:** Privacy Handbook: Manual práctico de privacidad, anonimato y seguridad digital
**Idioma:** Castellano (español de España, es-ES) — todo el contenido traducido íntegramente al castellano peninsular, con terminología técnica en castellano (ej: «navegador», «cortafuegos», «copia de seguridad», «correo basura»)
**Fuente:** https://github.com/privacyguides/privacyguides.org
**Commit base:** `b8fe881f510d564b5121540172099a2c9d8b7c31` (2026-12-08)
**Licencia del contenido:** CC BY-SA 4.0
**Licencia del código:** MIT

---

## 1. OBJETIVO

Crear un libro técnico profesional en español de España que recopile, traduzca,
organice y publique la documentación de Privacy Guides en múltiples formatos
(PDF, EPUB, HTML navegable y Markdown editable), con un sistema automatizado
de actualización desde el repositorio upstream.

---

## 2. ESTRUCTURA EDITORIAL DETALLADA

### Portada y front matter
- Portada (título, subtítulo, autoría, licencia CC BY-SA 4.0, fecha)
- Página de créditos y atribución
- Aviso de licencia
- Prólogo (adaptado de `docs/index.md`)
- Índice general
- Índice de tablas e ilustraciones

### PARTE I — Fundamentos de privacidad y seguridad

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 1 | Por qué importa la privacidad | `basics/why-privacy-matters.md` | 8 |
| 2 | Modelado de amenazas | `basics/threat-modeling.md` | 12 |
| 3 | Amenazas comunes | `basics/common-threats.md` | 10 |
| 4 | Mitos y conceptos erróneos | `basics/common-misconceptions.md` | 8 |
| 5 | Creación de cuentas | `basics/account-creation.md` | 6 |
| 6 | Eliminación de cuentas | `basics/account-deletion.md` | 6 |

### PARTE II — Esenciales tecnológicos

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 7 | Contraseñas: visión general | `basics/passwords-overview.md` | 8 |
| 8 | Gestores de contraseñas | `passwords.md` | 15 |
| 9 | Autenticación multifactor (2FA/MFA) | `basics/multi-factor-authentication.md`, `multi-factor-authentication.md` | 14 |
| 10 | Claves de seguridad hardware | `security-keys.md` | 8 |
| 11 | Hardware y dispositivos | `basics/hardware.md`, `mobile-phones.md` | 10 |
| 12 | Integridad del dispositivo | `device-integrity.md` | 6 |
| 13 | Seguridad del correo electrónico | `basics/email-security.md` | 8 |
| 14 | Proveedores de correo electrónico | `email.md` | 14 |
| 15 | Alias de correo electrónico | `email-aliasing.md` | 6 |
| 16 | Clientes de correo electrónico | `email-clients.md` | 10 |
| 17 | VPN: visión general y proveedores | `basics/vpn-overview.md`, `vpn.md` | 16 |

### PARTE III — Sistemas operativos

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 18 | Visión general de sistemas operativos | `os/index.md` | 4 |
| 19 | Windows | `os/windows/index.md`, `os/windows/group-policies.md` | 14 |
| 20 | macOS | `os/macos-overview.md` | 12 |
| 21 | Linux y escritorio | `os/linux-overview.md`, `desktop.md` | 18 |
| 22 | Android: visión general | `os/android-overview.md` | 6 |
| 23 | Android: distribuciones y apps | `android/index.md`, `android/distributions.md`, `android/general-apps.md`, `android/obtaining-apps.md` | 14 |
| 24 | iOS | `os/ios-overview.md` | 12 |
| 25 | Qubes OS | `os/qubes-overview.md` | 8 |

### PARTE IV — Navegación anónima y comunicación

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 26 | Tor: visión general | `tor.md`, `advanced/tor-overview.md` | 12 |
| 27 | Navegadores de escritorio | `desktop-browsers.md` | 14 |
| 28 | Navegadores móviles | `mobile-browsers.md` | 12 |
| 29 | Extensiones de navegador | `browser-extensions.md` | 6 |
| 30 | Buscadores privados | `search-engines.md` | 6 |
| 31 | DNS y resolución de nombres | `dns.md`, `advanced/dns-overview.md` | 14 |
| 32 | Comunicación en tiempo real | `real-time-communication.md` | 10 |
| 33 | Redes sociales | `social-networks.md` | 6 |
| 34 | Tipos de redes de comunicación | `advanced/communication-network-types.md` | 6 |
| 35 | Redes alternativas | `alternative-networks.md` | 4 |

### PARTE V — Servicios y proveedores recomendados

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 36 | Almacenamiento en la nube | `cloud.md` | 8 |
| 37 | Eliminación de corredores de datos | `data-broker-removals.md` | 8 |
| 38 | Servicios financieros privados | `financial-services.md` | 6 |
| 39 | Criptomonedas | `cryptocurrency.md` | 6 |
| 40 | Gestión de fotografías | `photo-management.md` | 6 |
| 41 | Mapas y navegación | `maps.md` | 4 |
| 42 | Agregadores de noticias | `news-aggregators.md` | 4 |
| 43 | Pagos anónimos | `advanced/payments.md` | 6 |

### PARTE VI — Software recomendado

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 44 | Cifrado de datos | `encryption.md` | 14 |
| 45 | Chat con IA privada | `ai-chat.md` | 6 |
| 46 | Calendarios | `calendar.md` | 4 |
| 47 | Cuadernos de notas | `notebooks.md` | 4 |
| 48 | Suites ofimáticas | `office-suites.md` | 4 |
| 49 | Colaboración en documentos | `document-collaboration.md` | 4 |
| 50 | Compartición de archivos | `file-sharing.md` | 6 |
| 51 | Pastebins ( pegar texto) | `pastebins.md` | 4 |
| 52 | Frontends alternativos | `frontends.md` | 6 |
| 53 | Redacción de datos | `data-redaction.md` | 4 |
| 54 | Herramientas de traducción | `language-tools.md` | 4 |
| 55 | Apps de salud y bienestar | `health-and-wellness.md` | 4 |

### PARTE VII — Autoalojamiento (self-hosting)

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 56 | Introducción al autoalojamiento | `self-hosting/index.md` | 8 |
| 57 | Filtrado DNS propio | `self-hosting/dns-filtering.md` | 6 |
| 58 | Servidores de correo propios | `self-hosting/email-servers.md` | 6 |
| 59 | Gestión de archivos propia | `self-hosting/file-management.md` | 6 |

### PARTE VIII — Hardware y red local

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 60 | Routers y configuración de red | `router.md` | 6 |

### PARTE IX — Activismo digital

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 61 | Introducción al activismo por la privacidad | `activism/index.md` | 4 |
| 62 | Caja de herramientas del activista | `activism/toolbox/index.md` + 22 tips | 18 |
| 63 | Recursos legales internacionales (DPA) | `activism/legal/dpa-directory.md` | 20 |

### PARTE X — Sobre el proyecto

| Cap. | Título | Fuente(s) | Págs. est. |
|------|--------|-----------|------------|
| 64 | Criterios de recomendación | `about/criteria.md` | 6 |
| 65 | Políticas del proyecto | `about/donation-acceptance-policy.md`, `about/executive-policy.md`, `privacy.md`, `about/notices.md` | 8 |
| 66 | Código de conducta | `CODE_OF_CONDUCT.md` | 4 |
| 67 | Comunidad y contribuciones | `about.md`, `about/contributors.md`, `about/jobs.md`, `about/services.md`, `about/statistics.md` | 6 |

### Back matter
- Glosario de términos
- Bibliografía y referencias
- Índice alfabético
- Historial de versiones del libro

---

## 3. CONVENCIONES EDITORIALES

### Traducción
- **Castellano (español de España, es-ES)** — todo el texto traducido al castellano peninsular
- Terminología técnica en castellano: «navegador» (no browser), «cortafuegos» (no firewall), «copia de seguridad» (no backup), «correo basura» (no spam), «pincho»/«memoria USB», «intérprete de órdenes» (no shell), «gestor de paquetes», etc.
- Nombres de productos, comandos, código y parámetros en original inglés
- Notas editoriales entre corchetes cuando se añada contexto externo

### Formato Markdown
- Mantener estructura de encabezados original (H1 → H2 → H3)
- Conservar tablas, listas, bloques de código
- Adaptar admonitions de MkDocs (`!!! note`) a formato Pandoc/LaTeX
- Referencias a imágenes: reescribir rutas relativas a `assets/`

### Figuras y diagramas
- Copiar imágenes de `docs/assets/` a `assets/` del proyecto
- Generar diagramas nuevos con Mermaid donde aplique (threat modeling, flujos de datos)

---

## 4. ARQUITECTURA TÉCNICA

```
book_maker-privacy_guides/
├── AUDITORIA.md
├── PROJECT_SPEC.md          # Este documento
├── README.md
├── LICENSE.md               # Licencia dual del proyecto
├── LICENSE-CC-BY-SA-4.0.txt # Texto CC BY-SA 4.0
├── LICENSE-CODE-MIT.txt     # Texto MIT
├── src/                     # Fuentes del libro (Markdown traducido)
│   ├── front/               # Portada, créditos, prólogo
│   ├── parte-01-fundamentos/
│   ├── parte-02-esenciales/
│   ├── parte-03-sistemas-operativos/
│   ├── parte-04-navegacion/
│   ├── parte-05-servicios/
│   ├── parte-06-software/
│   ├── parte-07-autoalojamiento/
│   ├── parte-08-hardware-red/
│   ├── parte-09-activismo/
│   ├── parte-10-proyecto/
│   └── back/                # Glosario, bibliografía, índice
├── assets/                  # Imágenes copiadas de privacyguides.org
├── templates/               # Plantillas Pandoc/LaTeX/MkDocs
├── scripts/                 # Automatización
│   ├── fetch_upstream.py    # Descargar/actualizar desde GitHub
│   ├── diff_content.py      # Detectar cambios respecto a versión anterior
│   ├── build_book.py        # Orquestador de generación
│   ├── validate.py          # Control de calidad
│   └── lib/                 # Librerías compartidas
├── upstream/                # Copia local del repo privacyguides.org (solo lectura)
├── output/                  # Publicaciones generadas
│   ├── privacy-handbook.pdf
│   ├── privacy-handbook.epub
│   └── html/
├── changelog/
│   └── CHANGELOG.md         # Historial de versiones del libro
├── validation/
│   └── validation-report.md # Informe de validación pre-publicación
└── .github/
    └── workflows/
        └── update.yml       # CI: detectar cambios upstream y regenerar
```

---

## 5. FORMATOS DE SALIDA

| Formato | Herramienta | Comando base |
|---------|-------------|--------------|
| PDF | Pandoc + XeLaTeX | `pandoc src/**/*.md -o output/privacy-handbook.pdf --pdf-engine=xelatex` |
| EPUB | Pandoc | `pandoc src/**/*.md -o output/privacy-handbook.epub` |
| HTML | MkDocs Material | `mkdocs build` con `mkdocs.yml` generado desde `src/` |
| Markdown | — | Los archivos en `src/` ya son Markdown editable |

---

## 6. SISTEMA DE ACTUALIZACIÓN AUTOMATIZADA

1. **GitHub Action** (`update.yml`) se ejecuta semanalmente
2. `fetch_upstream.py` descarga el último commit de `privacyguides/privacyguides.org`
3. `diff_content.py` compara con la versión anterior registrada en `changelog/`
4. Genera un informe de cambios (archivos nuevos, modificados, eliminados)
5. Marca los capítulos afectados en `src/` para retraducción
6. Regenera los formatos de salida
7. Crea un commit en `changelog/` con el diff detectado

---

## 7. CONTROL DE CALIDAD (CHECKLIST PRE-PUBLICACIÓN)

- [ ] Integridad documental: todos los archivos fuente tienen capítulo asignado
- [ ] Traducciones revisadas (es-ES correcto, sin máquina sin revisar)
- [ ] Enlaces internos funcionando
- [ ] Imágenes presentes y con ruta correcta
- [ ] Tablas bien formateadas
- [ ] Bloques de código con sintaxis correcta
- [ ] Referencias cruzadas correctas
- [ ] PDF generado sin errores de LaTeX
- [ ] EPUB válido (check con epubcheck)
- [ ] HTML navegable y responsive
- [ ] Informe de validación generado
