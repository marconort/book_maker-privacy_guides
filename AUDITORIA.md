# AUDITORÍA DEL REPOSITORIO — Privacy Guides

**Fecha de auditoría:** 2026-12-10
**Repositorio fuente:** https://github.com/privacyguides/privacyguides.org
**Commit analizado:** `b8fe881f510d564b5121540172099a2c9d8b7c31`
**Fecha del commit:** 2026-12-08 12:32:22 UTC
**Rama:** `main`

---

## 1. ESTRUCTURA DEL REPOSITORIO

```
privacyguides.org/
├── docs/                    # Documentación principal (124 archivos .md)
│   ├── index.md             # Página de inicio
│   ├── basics/              # Fundamentos (11 archivos)
│   ├── advanced/            # Temas avanzados (4 archivos)
│   ├── os/                  # Sistemas operativos (8 archivos)
│   ├── android/             # Android (4 archivos)
│   ├── self-hosting/        # Autoalojamiento (4 archivos)
│   ├── activism/            # Activismo (28 archivos)
│   ├── about/               # Acerca de (13 archivos)
│   ├── meta/                # Guías de contribución (8 archivos)
│   ├── assets/              # Imágenes y recursos gráficos
│   └── *.md (44 archivos en raíz de docs/)
├── blog/                    # Artículos de blog (96 archivos .md, 67 MB)
├── theme/                   # Tema personalizado de MkDocs
├── includes/                # Fragmentos reutilizables
├── tools/                   # Herramientas de build
├── mkdocs.yml               # Configuración de navegación principal
├── mkdocs.blog.yml          # Configuración del blog
├── LICENSE                  # CC BY-SA 4.0 (contenido)
├── LICENSE-CODE             # MIT (código)
├── LICENSES/                # Licencias de terceros (imágenes, etc.)
└── REUSE.toml               # Anotaciones de licencia SPDX
```

---

## 2. INVENTARIO DE DOCUMENTOS

| Categoría | Archivos .md | Líneas | Palabras aprox. |
|-----------|-------------|--------|-----------------|
| **docs/** (contenido editorial) | 124 | 19.158 | ~152.500 |
| **blog/** (artículos) | 96 | — | — |
| **Total** | **223** | — | — |

### Distribución por sección (docs/):

| Sección | Archivos | Descripción |
|---------|----------|-------------|
| Raíz de `docs/` | 44 | Guías principales (VPN, email, navegadores, cifrado, etc.) |
| `basics/` | 11 | Fundamentos: amenazas, threat modeling, contraseñas, MFA |
| `advanced/` | 4 | DNS, Tor, pagos, tipos de red |
| `os/` | 8 | Windows, macOS, Linux, Android, iOS, Qubes |
| `android/` | 4 | Distribuciones, apps, obtención de apps |
| `self-hosting/` | 4 | DNS filtering, servidores de email, gestión de archivos |
| `activism/` | 28 | Toolbox del activista, recursos legales |
| `about/` | 13 | Políticas, equipo, comunidad, código de conducta |
| `meta/` | 8 | Guías de contribución (no contenido editorial) |

### Recursos adicionales:
- **Imágenes:** 643 archivos (PNG, WebP, SVG, JPG)
- **Tablas Markdown:** 85 archivos contienen tablas
- **Bloques de código:** 80 bloques ```` ``` ````
- **Diagramas Mermaid:** 0 (no se usan)
- **Referencias a imágenes locales:** 401 enlaces internos a `assets/`

---

## 3. VOLUMEN ESTIMADO

| Métrica | Valor |
|---------|-------|
| Archivos Markdown en `docs/` | 124 |
| Líneas de contenido en `docs/` | 19.158 |
| Palabras en `docs/` | ~152.500 (~200 páginas A4 estimadas) |
| Archivos en `blog/` | 96 (no incluidos en el libro) |
| Imágenes totales | 643 |
| Tamaño de `docs/` | 11 MB |
| Tamaño de `blog/` | 67 MB |

**Estimación de traducción:** ~150.000 palabras. A ritmo de 2.000 palabras/día, ~75 días de trabajo editorial.

---

## 4. LICENCIAS DETECTADAS

| Componente | Licencia | ¿Permite obras derivadas? | ¿Requiere atribución? |
|------------|-----------|---------------------------|----------------------|
| **Contenido (docs/, blog/)** | **CC BY-SA 4.0** | ✅ Sí (ShareAlike: debe licenciarse igual) | ✅ Sí |
| **Código (scripts, tema)** | **MIT** | ✅ Sí | ✅ Sí (incluir aviso) |
| Imágenes de terceros | Varias (CC0, CC-BY, Pexels, Unsplash, Propietarias) | Según licencia individual | Según licencia |

### Implicaciones para el libro:
1. ✅ **Se puede crear una obra derivada** (traducción = adaptación) bajo CC BY-SA 4.0.
2. ⚠️ **El libro derivado debe licenciarse bajo CC BY-SA 4.0** (cláusula ShareAlike).
3. ✅ **Debe incluirse atribución** a Privacy Guides y al autor original (Jonah Aragon).
4. ✅ Las traducciones son consideradas "Adapted Material" bajo CC BY-SA 4.0.

---

## 5. PROPUESTA DE ÍNDICE DEL LIBRO

Adaptado a la estructura real del repositorio, organizado en capítulos temáticos:

### **PARTE I — FUNDAMENTOS**
1. Por qué importa la privacidad (`basics/why-privacy-matters.md`)
2. Modelado de amenazas (`basics/threat-modeling.md`)
3. Amenazas comunes (`basics/common-threats.md`)
4. Mitos y conceptos erróneos (`basics/common-misconceptions.md`)
5. Creación y eliminación de cuentas (`basics/account-creation.md`, `basics/account-deletion.md`)

### **PARTE II — TECHNOLOGÍA ESENCIAL**
6. Contraseñas (`basics/passwords-overview.md`, `passwords.md`)
7. Autenticación multifactor (`basics/multi-factor-authentication.md`, `multi-factor-authentication.md`, `security-keys.md`)
8. Hardware y dispositivos (`basics/hardware.md`, `mobile-phones.md`, `device-integrity.md`)
9. Seguridad del correo electrónico (`basics/email-security.md`, `email.md`, `email-aliasing.md`, `email-clients.md`)
10. VPN (`basics/vpn-overview.md`, `vpn.md`)

### **PARTE III — SISTEMAS OPERATIVOS**
11. Visión general de SO (`os/index.md`)
12. Windows (`os/windows/index.md`, `os/windows/group-policies.md`)
13. macOS (`os/macos-overview.md`)
14. Linux (`os/linux-overview.md`, `desktop.md`)
15. Android (`os/android-overview.md`, `android/`)
16. iOS (`os/ios-overview.md`)
17. Qubes OS (`os/qubes-overview.md`)

### **PARTE IV — NAVEGACIÓN Y COMUNICACIÓN**
18. Tor (`tor.md`, `advanced/tor-overview.md`)
19. Navegadores de escritorio (`desktop-browsers.md`)
20. Navegadores móviles (`mobile-browsers.md`)
21. Extensiones de navegador (`browser-extensions.md`)
22. Buscadores (`search-engines.md`)
23. DNS (`dns.md`, `advanced/dns-overview.md`)
24. Redes de comunicación (`real-time-communication.md`, `advanced/communication-network-types.md`)
25. Redes sociales (`social-networks.md`)

### **PARTE V — SERVICIOS Y PROVEEDORES**
26. Almacenamiento en la nube (`cloud.md`)
27. Eliminación de corredores de datos (`data-broker-removals.md`)
28. Servicios financieros (`financial-services.md`)
29. Criptomonedas (`cryptocurrency.md`)
30. Gestión de fotos (`photo-management.md`)
31. Mapas (`maps.md`)
32. Agregadores de noticias (`news-aggregators.md`)

### **PARTE VI — SOFTWARE RECOMENDADO**
33. Gestores de contraseñas (`passwords.md`)
34. Cifrado (`encryption.md`)
35. Herramientas de IA (`ai-chat.md`)
36. Calendarios, notas, ofimática (`calendar.md`, `notebooks.md`, `office-suites.md`)
37. Compartición de archivos, pastebins, фрон-tends (`file-sharing.md`, `pastebins.md`, `frontends.md`)
38. Redes alternativas (`alternative-networks.md`)
39. Herramientas de salud, idiomas, redacción de datos (`health-and-wellness.md`, `language-tools.md`, `data-redaction.md`)

### **PARTE VII — AUTOALOJAMIENTO**
40. Filtrado DNS, servidores de correo, gestión de archivos (`self-hosting/`)

### **PARTE VIII — TEMAS AVANZADOS**
41. Tipos de red de comunicación (`advanced/communication-network-types.md`)
42. Pagos anónimos (`advanced/payments.md`)
43. Integridad del dispositivo (`device-integrity.md`)
44. Enrutadores (`router.md`)

### **PARTE IX — ACTIVISMO Y COMUNIDAD**
45. Caja de herramientas del activista (`activism/toolbox/`)
46. Recursos legales internacionales (`activism/legal/dpa-directory.md`)

### **PARTE X — SOBRE EL PROYECTO**
47. Criterios de recomendación (`about/criteria.md`)
48. Políticas y código de conducta (`about/`, `CODE_OF_CONDUCT.md`)

---

## 6. ARQUITECTURA TÉCNICA PROPUESTA

### Stack tecnológico:

| Componente | Tecnología | Propósito |
|------------|-----------|-----------|
| **Procesamiento Markdown** | Python + `markdown` / `mistune` | Parseo y transformación de MD |
| **Generación PDF** | Pandoc + XeLaTeX | PDF profesional con portada e índice |
| **Generación EPUB** | Pandoc + Calibre (opcional) | Libro electrónico |
| **Generación HTML** | MkDocs Material o Pandoc | Sitio navegable |
| **Diagramas** | Mermaid (añadido) | Diagramas de threat modeling, flujos |
| **Automatización** | GitHub Actions + Python | Detección de cambios, regeneración |
| **Control de versiones** | Git (este repo) | Historial de cambios del libro |

### Estructura de carpetas propuesta para el repo de trabajo:

```
book_maker-privacy_guides/
├── AUDITORIA.md             # Este informe
├── PROJECT_SPEC.md          # Especificaciones ampliadas
├── README.md
├── src/                     # Fuentes del libro (MD traducidos)
│   ├── 00-portada.md
│   ├── 01-introduccion.md
│   ├── parte-01-fundamentos/
│   ├── parte-02-tecnologia-esencial/
│   └── ...
├── assets/                  # Imágenes copiadas de privacyguides.org
├── templates/               # Plantillas Pandoc/LaTeX
├── scripts/                 # Scripts de automatización
│   ├── fetch_updates.py     # Descargar nuevas versiones
│   ├── diff_content.py      # Detectar cambios
│   ├── translate.py         # Asistencia de traducción
│   ├── build_pdf.sh         # Generar PDF
│   ├── build_epub.sh        # Generar EPUB
│   └── build_html.sh        # Generar HTML
├── output/                  # Publicaciones generadas
│   ├── privacy-handbook.pdf
│   ├── privacy-handbook.epub
│   └── html/
├── changelog/               # Historial de versiones
│   └── CHANGELOG.md
└── validation/              # Informes de validación
    └── validation-report.md
```

---

## 7. PLAN DE IMPLEMENTACIÓN POR FASES

| Fase | Descripción | Estado |
|------|-------------|--------|
| **1. Auditoría** | Análisis completo del repositorio fuente | ✅ **COMPLETADA** |
| **2. Diseño editorial** | Aprobación del índice y estructura del libro | ⏳ Pendiente de aprobación |
| **3. Arquitectura técnica** | Configurar entorno, scripts y plantillas | ⏳ Pendiente |
| **4. Recopilación** | Copiar contenido fuente a `src/` | ⏳ Pendiente |
| **5. Traducción** | Traducir al español de España por capítulos | ⏳ Pendiente |
| **6. Maquetación** | Generar PDF, EPUB, HTML | ⏳ Pendiente |
| **7. Validación** | Revisión de calidad y generación de informe | ⏳ Pendiente |
| **8. Publicación** | Entrega de formatos finales | ⏳ Pendiente |
| **9. Automatización** | Pipeline de actualización desde upstream | ⏳ Pendiente |

---

## 8. NOTAS IMPORTANTES

1. **El blog (96 archivos, 67 MB) no se incluirá** en el libro; es contenido episódico, no estructural.
2. **La sección `meta/` (8 archivos) es interna** del equipo de Privacy Guides; se puede incluir como apéndice sobre metodología o excluirse.
3. **La licencia CC BY-SA 4.0 obliga a licenciar el libro derivado bajo la misma licencia.** Esto debe indicarse claramente en la portada y en los créditos.
4. **Las traducciones al español son "Adapted Material"** bajo CC BY-SA 4.0, lo que está permitido.
5. **No se modificará el repositorio original** de Privacy Guides; se trabajará sobre copias en este repo.
