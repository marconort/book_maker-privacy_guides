---
fuente: "upstream/privacyguides.org/docs/maps.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Aplicaciones de mapas y navegación recomendadas"
titulo: "Mapas y navegación"
icon: material/map
descripcion: Proveedores de mapas y aplicaciones de navegación respetuosos con la privacidad que no construyen un perfil publicitario basado en tus búsquedas y ubicaciones.
---

<!--
SPDX-FileCopyrightText: 2025-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Usa una **aplicación de mapas y navegación** que no construya un perfil publicitario basado en tus búsquedas y tu historial de ubicaciones. En lugar de usar Google Maps, Apple Maps o Waze, recomendamos estas alternativas respetuosas con la privacidad.

Las recomendaciones aquí no recopilan información personal identificable (PII) según la política de privacidad de cada aplicación. **No hay garantía** de que estas políticas de privacidad se cumplan.

## Organic Maps

<div class="admonition recommendation" markdown>

![Logo de Organic Maps](assets/images/maps/organic-maps.svg){ align=right }

**Organic Maps** es una aplicación de código abierto desarrollada por la comunidad para mostrar mapas y navegación estilo GPS para peatones, conductores y ciclistas. La aplicación ofrece mapas mundiales sin conexión basados en datos de OpenStreetMap, y navegación con privacidad —sin rastreo de ubicación, sin recopilación de datos, y sin anuncios. La aplicación se puede usar completamente sin conexión.

Las funciones incluyen rutas en bicicleta, senderos de montaña y caminos peatonales, navegación paso a paso con guía de voz, y planificación de rutas de transporte público (solo disponible en regiones y ciudades compatibles).

[:octicons-home-16: Página principal](https://organicmaps.app){ .md-button .md-button--primary }
[:octicons-eye-16:](https://organicmaps.app/privacy){ .card-link title="Política de privacidad" }
[:octicons-code-16:](https://github.com/organicmaps/organicmaps){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=app.organicmaps)
- [:simple-appstore: App Store](https://apps.apple.com/app/organic-maps/id1567437057)
- [:simple-github: GitHub](https://github.com/organicmaps/organicmaps/releases)
- [:simple-linux: Linux](https://flathub.org/apps/app.organicmaps.desktop)

</details>

</div>

Ten en cuenta que Organic Maps es una aplicación simple y básica que carece de ciertas funciones que muchos usuarios podrían esperar, como imágenes de satélite, imágenes de Street View e información de tráfico en tiempo real.

## OsmAnd

<div class="admonition recommendation" markdown>

![Logo de OsmAnd](assets/images/maps/osmand.svg){ align=right }

**OsmAnd** es una aplicación de mapas y navegación sin conexión de código abierto basada en OpenStreetMap que ofrece navegación paso a paso para caminar, ir en bicicleta, conducir, así como transporte público. Puedes encontrar una visión detallada de las [funciones](https://wiki.openstreetmap.org/wiki/OsmAnd#Features) compatibles de OsmAnd en la wiki de OpenStreetMap.

[:octicons-home-16: Página principal](https://osmand.net){ .md-button .md-button--primary }
[:octicons-eye-16:](https://osmand.net/docs/legal/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://osmand.net/docs/intro){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/osmandapp){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=net.osmand)
- [:simple-appstore: App Store](https://apps.apple.com/us/app/id934850257)
- [:simple-android: Android](https://osmand.net/docs/versions/free-versions)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Identificador único de usuario</p>

OsmAnd genera un [identificador único de usuario (UUID)](https://osmand.net/docs/legal/terms-of-use/#6-unique-user-indentifier) para cada instalación de la aplicación que rota cada tres meses y se usa para informes internos y estadísticas. El UUID también se envía a los servidores de OsmAnd al descargar mapas. En Android, hay un ajuste que controla si el UUID se envía con cada solicitud de descarga. Desde la pantalla de inicio, ve a :material-menu: → :gear: **Ajustes** → :gear: **Ajustes de OsmAnd** → :material-web: **Identificadores**.

- [ ] Desmarca **Enviar identificador único de usuario (UUID)**

Este ajuste no está disponible en la aplicación de iOS.

</div>

La aplicación también incluye un ajuste para compartir datos anónimos sobre tus mapas descargados y las funciones que usas. Este ajuste está desactivado por defecto en Android, pero habilitado por defecto en iOS. Para desactivarlo en la aplicación de iOS, toca el :material-menu: en la pantalla de inicio para encontrar el menú :gear: **Ajustes**. Selecciona eso, luego selecciona :gear: **Ajustes de OsmAnd**.

- [ ] Desmarca **Enviar datos anónimos**

OsmAnd te permite superponer o subyacer datos de mapas externos, como imágenes de satélite de Microsoft o [datos de tráfico](https://themm.net/public/osmand_traffic) de Google, aunque este último es ignorado por la planificación automática de rutas. OsmAnd también tiene una integración opcional de imágenes de street view proporcionadas por [Mapillary](https://mapillary.com).

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- No debe recopilar PII según su política de privacidad.
- No debe requerir que los usuarios creen una cuenta con ellos.
- No debe requerir que los usuarios compartan datos de ubicación. Si el usuario opta por compartir su ubicación, estos datos deben ser anonimizados.
- Debe retener la funcionalidad básica cuando está sin conexión y permitir a los usuarios descargar mapas para uso sin conexión.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Las aplicaciones deberían ser de código abierto.
- Debería tener planificación de rutas para transporte público.
- Debería tener información de tráfico en tiempo real para la planificación de rutas.
- Debería admitir funciones avanzadas como información detallada de tiendas/puntos de interés (POI) y reseñas, mapas topográficos, e imágenes de satélite y street view.
