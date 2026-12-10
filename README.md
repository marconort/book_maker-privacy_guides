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
# Generar el libro (PDF + PDF edición impresa + EPUB + HTML + Markdown)
python scripts/build_book.py --format all

# Validar antes de publicar
python scripts/validate.py

# Actualizar desde upstream (local)
python scripts/fetch_upstream.py   # descarga privacyguides.org → upstream/
python scripts/diff_content.py      # detecta cambios y marca capítulos en src/
```

## Automatización de actualización

El workflow `.github/workflows/update.yml` se ejecuta cada lunes (y manualmente desde la pestaña *Actions*):

1. `fetch_upstream.py` descarga el último `main` de privacyguides.org y registra el commit en `changelog/upstream-version.txt`.
2. `diff_content.py` compara con la versión anterior, genera `changelog/last-diff.md` y marca los capítulos afectados en `src/` como `estado: pendiente-actualizar`.
3. `build_book.py` regenera los cinco formatos y `validate.py` verifica la calidad.
4. Se hace commit automático del informe y de los capítulos marcados.

Para aplicar una actualización: revisa los capítulos marcados, re-tradúcelos, pasa su frontmatter a `estado: traducido` con el nuevo `ultima-sync`, y regenera.
