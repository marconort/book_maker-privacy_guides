---
fuente: "upstream/privacyguides.org/docs/pastebins.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: "Pastebins"
icon: material/content-paste
description: Estas herramientas te permiten tener control total sobre cualquier dato que pegues y compartas con terceros.
cover: pastebins.webp
---

<!--
SPDX-FileCopyrightText: 2016-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Los [**pastebins**](https://en.wikipedia.org/wiki/Pastebin) son servicios en línea que se utilizan sobre todo para compartir grandes bloques de código de forma cómoda y eficiente. Los pastebins listados aquí emplean cifrado en el lado del cliente y protección con contraseña para el contenido pegado; ambas funciones impiden que el operador del sitio web o del servidor lea o acceda al contenido de cualquier paste.

## PrivateBin

<div class="admonition recommendation" markdown>

![PrivateBin logo](assets/images/pastebins/privatebin.svg){ align=right }

**PrivateBin** es un pastebin en línea minimalista y de código abierto donde el servidor no puede descifrar ni leer ningún dato pegado que envíes. Los datos se cifran/descifran en el navegador usando AES de 256 bits. Es la versión mejorada de ZeroBin.

[:octicons-home-16: Página principal](https://privatebin.info){ .md-button .md-button--primary }
[:octicons-server-16:](https://privatebin.info/directory){ .card-link title="Instancias públicas"}
[:octicons-info-16:](https://github.com/PrivateBin/PrivateBin/wiki/FAQ){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/PrivateBin/PrivateBin){ .card-link title="Código fuente" }

</div>

## Paaster

<div class="admonition recommendation" markdown>

![Paaster logo](assets/images/pastebins/paaster.svg){ align=right }

**Paaster** es una aplicación de pastebin segura y fácil de usar que da prioridad a la privacidad y la sencillez. Con cifrado de extremo a extremo e historial de pastes, Paaster garantiza que tu código pegado siga siendo confidencial y accesible.

[:octicons-home-16: Página principal](https://paaster.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://paaster.io/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/WardPearce/paaster#security){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/WardPearce/paaster){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/WardPearce){ .card-link title="Contribuir" }

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

### Requisitos mínimos

- Debe ser de código abierto.
- Debe cifrar los datos pegados en el lado del cliente antes de enviarlos al servidor.
- Debe admitir archivos protegidos con contraseña.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto de esta categoría. Nuestras recomendaciones pueden no incluir todas o alguna de estas funcionalidades, pero las que sí las incluyen pueden clasificarse mejor que otras en esta página.

- Debería tener una auditoría publicada por un tercero independiente de reputación.
