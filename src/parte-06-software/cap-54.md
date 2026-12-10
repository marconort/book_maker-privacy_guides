---
fuente: "upstream/privacyguides.org/docs/language-tools.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: "Herramientas de idiomas"
icon: material/alphabetical-variant
description: Estas herramientas de idiomas no envían tu texto de entrada a un servidor y pueden utilizarse sin conexión y autoalojadas.
cover: language-tools.webp
---

<!--
SPDX-FileCopyrightText: 2024-2026 Jonah Aragon
SPDX-FileCopyrightText: 2024-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

El texto introducido en correctores gramaticales, ortográficos y de estilo, así como en servicios de traducción, puede contener información sensible que puede almacenarse en sus servidores durante un tiempo indefinido y venderse a terceros. Las herramientas de idiomas listadas en esta página no almacenan tu texto enviado en un servidor y pueden autoalojarse y utilizarse sin conexión para tener el máximo control sobre tus datos.

## Herramientas de traducción

### LibreTranslate

<div class="admonition recommendation" markdown>

![LibreTranslate logo](assets/images/language-tools/libretranslate.png){ align=right }

**LibreTranslate** es una interfaz web y un servidor API de traducción automática gratuitos y de código abierto. Utiliza modelos de [Argos Translate](https://github.com/argosopentech/argos-translate) en el backend para las traducciones.

[:octicons-home-16: Página principal](https://libretranslate.com){ .md-button .md-button--primary }
[:octicons-server-16:](https://github.com/LibreTranslate/LibreTranslate#mirrors){ .card-link title="Instancias públicas" }
[:octicons-code-16:](https://github.com/LibreTranslate/LibreTranslate){ .card-link title="Código fuente" }

</div>

Puedes usar LibreTranslate a través de una serie de instancias públicas, algunas de las cuales ofrecen un servicio onion de [Tor](cap-26.md) o un eepsite de [I2P](cap-35.md#i2p-the-invisible-internet-project). También puedes alojar el software tú mismo para tener el máximo control sobre el texto enviado para su traducción.

Utilizamos una instancia autoalojada de LibreTranslate para traducir automáticamente las publicaciones de nuestro [foro](https://discuss.privacyguides.net) a varios idiomas.

Utilizamos la extensión de VSCode en la configuración de nuestro repositorio de GitHub para encontrar cualquier error gramatical y ortográfico en nuestro sitio web y en nuestros artículos.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

- Debe ser de código abierto.
- Debe funcionar completamente sin conexión.
