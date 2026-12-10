# Privacy Handbook

**Manual práctico de privacidad, anonimato y seguridad digital en castellano**

Traducción y adaptación al español de España de [Privacy Guides](https://privacyguides.org).

## Estado del proyecto

- ✅ Fase 1: Auditoría completada (`AUDITORIA.md`)
- ✅ Fase 2: Diseño editorial completado (`PROJECT_SPEC.md`)
- ✅ Fase 3: Arquitectura técnica (estructura y scripts)
- ✅ Fase 4: Recopilación de contenido (109 archivos desde upstream `b8fe881`)
- ✅ Fase 5: Traducción al castellano (109/109 archivos, es-ES)
- ✅ Fase 6: Maquetación (PDF 603 págs. + EPUB + HTML + Markdown en `output/`)
- ✅ Fase 7: Validación (13 OK / 0 errores — `validation/validation-report.md`)
- ✅ Fase 8: Publicación local de formatos
- ⏳ Fase 9: Automatización de actualización desde upstream (CI semanal)

## Estructura

```
src/          Fuentes Markdown del libro (por partes y capítulos)
assets/       Imágenes y recursos gráficos
scripts/      Automatización (fetch, diff, build, validate)
templates/    Plantillas para Pandoc/LaTeX/MkDocs
upstream/     Copia local de privacyguides.org (solo lectura)
output/       PDF, EPUB y HTML generados
changelog/    Historial de versiones
validation/   Informes de control de calidad
```

## Licencias

- **Contenido:** [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) (heredado de Privacy Guides)
- **Código:** [MIT](LICENSE-CODE-MIT.txt)
- Ver [LICENSE.md](LICENSE.md) para más detalles.

## Uso rápido

```bash
# Descargar/actualizar fuente upstream
python scripts/fetch_upstream.py

# Detectar cambios respecto a la versión anterior
python scripts/diff_content.py

# Validar calidad del contenido en src/
python scripts/validate.py

# Generar el libro (PDF + EPUB + HTML)
python scripts/build_book.py --format all
```
