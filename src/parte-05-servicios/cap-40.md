---
fuente: "upstream/privacyguides.org/docs/photo-management.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Gestión de fotos"
icon: material/image
descripcion: Estas herramientas de gestión de fotos mantienen tus fotos personales a salvo de las miradas indiscretas de los proveedores de almacenamiento en la nube y otras partes no autorizadas.
---

<!--
SPDX-FileCopyrightText: 2023-2026 Jonah Aragon
SPDX-FileCopyrightText: 2023-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }
- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

La mayoría de las **soluciones de gestión de fotos** en la nube como Google Photos, Flickr y Amazon Photos no aseguran tus fotos contra el acceso por parte del propio proveedor de almacenamiento en la nube. Estas opciones mantienen tus fotos personales privadas, permitiéndote compartirlas solo con familiares y personas de confianza.

## Ente Photos

<div class="admonition recommendation" markdown>

![Logo de Ente](assets/images/photo-management/ente.svg){ align=right }

**Ente Photos** es un servicio de copia de seguridad de fotos cifrado de extremo a extremo que admite copias de seguridad automáticas en iOS y Android. Su código es totalmente de código abierto, tanto del lado del cliente como del lado del servidor. También es [autoalojable](https://github.com/ente/ente/tree/main/server#self-hosting).

El plan gratuito ofrece 10 GB de almacenamiento siempre que uses el servicio al menos una vez al año.

[:octicons-home-16: Página principal](https://ente.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://ente.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://ente.com/faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ente/ente){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=io.ente.photos)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1542026904)
- [:simple-github: GitHub](https://github.com/ente-io/ente/releases?q=photos)
- [:simple-android: Android](https://ente.com/download)
- [:fontawesome-brands-windows: Windows](https://ente.com/download)
- [:simple-apple: macOS](https://ente.com/download)
- [:simple-linux: Linux](https://ente.com/download)
- [:octicons-browser-16: Web](https://photos.ente.com)

</details>

</div>

El código fuente del lado del servidor y la infraestructura subyacente de Ente Photos fueron sometidos a una auditoría por [Cure53](https://ente.com/blog/cern-audit) en octubre de 2025. Auditorías anteriores fueron completadas por [Cure53](https://ente.com/blog/cryptography-audit) en marzo de 2023 y por [Fallible](https://ente.com/reports/Fallible-Audit-Report-19-04-2023.pdf) en abril de 2023.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- Los proveedores alojados en la nube deben imponer E2EE.
- Debe ofrecer un plan gratuito o período de prueba para probar.
- Debe admitir autenticación multifactor TOTP o FIDO2, o inicios de sesión con clave de paso (passkey).
- Debe ofrecer una interfaz web que admita funcionalidad básica de gestión de archivos.
- Debe permitir exportaciones fáciles de todos los archivos/documentos.
- Debe ser de código abierto.

### Caso óptimo

- Debería tener una auditoría publicada de una tercera parte reputada e independiente.
