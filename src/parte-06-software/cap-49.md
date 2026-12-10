---
fuente: "upstream/privacyguides.org/docs/document-collaboration.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Colaboración en documentos
icon: material/account-group
description: La mayoría de las suites ofimáticas en línea no admiten cifrado de extremo a extremo, lo que significa que el proveedor de la nube tiene acceso a todo lo que haces.
cover: document-collaboration.webp
---

<!--
SPDX-FileCopyrightText: 2016-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

La mayoría de las plataformas de **colaboración en documentos** en línea, como Google Drive, no admiten cifrado de extremo a extremo, lo que significa que el proveedor de la nube tiene acceso a todo lo que haces. La política de privacidad del proveedor puede proteger legalmente tus derechos, pero no proporciona restricciones técnicas de acceso.

## CryptPad

<div class="admonition recommendation" markdown>

![CryptPad logo](assets/images/document-collaboration/cryptpad.svg){ align=right }

**CryptPad** es una alternativa privada por diseño a las suites ofimáticas completas y populares. Todo el contenido de este servicio web está cifrado de extremo a extremo y se puede compartir con otros usuarios fácilmente.

[:material-star-box: Lee nuestra última reseña de CryptPad.](https://www.privacyguides.org/articles/2025/02/07/cryptpad-review)

[:octicons-home-16: Página principal](https://cryptpad.fr){ .md-button .md-button--primary }
[:octicons-eye-16:](https://cryptpad.fr/pad/#/2/pad/view/GcNjAWmK6YDB3EO2IipRZ0fUe89j43Ryqeb4fjkjehE){ .card-link title="Política de privacidad" }
[:octicons-server-16:](https://cryptpad.org/instances){ .card-link title="Instancias públicas" }
[:octicons-info-16:](https://docs.cryptpad.fr){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/xwiki-labs/cryptpad){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://opencollective.com/cryptpad){ .card-link title="Contribuir" }

</details>

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

### Requisitos mínimos

- Debe ser de código abierto.
- Debe hacer los archivos accesibles mediante WebDAV a menos que sea imposible debido al cifrado de extremo a extremo.
- Debe tener clientes de sincronización para Linux, macOS y Windows.
- Debe admitir la edición de documentos y hojas de cálculo.
- Debe admitir la colaboración en documentos en tiempo real.
- Debe admitir la exportación de documentos a formatos de documento estándar (p. ej., ODF).

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto de esta categoría. Nuestras recomendaciones pueden no incluir todas o alguna de estas funcionalidades, pero las que sí las incluyen pueden clasificarse mejor que otras en esta página.

- Debería almacenar los archivos en un sistema de archivos convencional.
- Debería admitir la autenticación multifactor TOTP o FIDO2, o inicios de sesión con passkey.
