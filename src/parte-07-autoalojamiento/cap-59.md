---
fuente: "upstream/privacyguides.org/docs/self-hosting/file-management.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Gestión de archivos
meta_title: "Herramientas de gestión de archivos autoalojadas - Privacy Guides"
icon: material/file-multiple-outline
description: Para nuestros lectores más técnicos, las herramientas de gestión de archivos autoalojadas pueden proporcionar garantías de privacidad adicionales al tener el control máximo sobre tus datos.
cover: cloud.webp
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Autoalojar tus propias herramientas de **gestión de archivos** puede ser una buena idea para reducir el riesgo de fallos de cifrado en los clientes nativos de un proveedor de la nube.

## Gestión de fotos

### PhotoPrism

<div class="admonition recommendation" markdown>

![PhotoPrism logo](../assets/images/self-hosting/photoprism.svg){ align=right }

**PhotoPrism** es una plataforma para gestionar fotos. Admite la sincronización y compartición de álbumes, así como una variedad de otras [funciones](https://photoprism.app/features). No incluye cifrado de extremo a extremo, por lo que es mejor alojarla en un servidor en el que confíes y que esté bajo tu control.

[:octicons-home-16: Página principal](https://photoprism.app){ .md-button .md-button--primary }
[:octicons-eye-16:](https://photoprism.app/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://photoprism.app/kb){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/photoprism){ .card-link title="Código fuente" }

</div>

## Compartir y sincronizar archivos

### FreedomBox

<div class="admonition recommendation" markdown>

![FreedomBox logo](../assets/images/self-hosting/freedombox.svg){ align=right }

**FreedomBox** es un sistema operativo diseñado para ejecutarse en un [ordenador de placa única (SBC)](https://en.wikipedia.org/wiki/Single-board_computer). Su propósito es facilitar la configuración de aplicaciones de servidor para casos de uso como compartir archivos.

[:octicons-home-16: Página principal](https://freedombox.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://wiki.debian.org/FreedomBox/Manual){ .card-link title="Documentación" }
[:octicons-code-16:](https://salsa.debian.org/freedombox-team/freedombox){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://freedomboxfoundation.org/donate){ .card-link title="Contribuir" }

</div>

### Nextcloud

<div class="admonition recommendation" markdown>

![Nextcloud logo](../assets/images/self-hosting/nextcloud.svg){ align=right }

**Nextcloud** es un conjunto de software cliente-servidor gratuito y de código abierto para crear tus propios servicios de alojamiento de archivos en un servidor privado que tú controlas.

[:octicons-home-16: Página principal](https://nextcloud.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://nextcloud.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://nextcloud.com/support){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/nextcloud){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://nextcloud.com/contribute){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.nextcloud.client)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1125420102)
- [:simple-github: GitHub](https://github.com/nextcloud/android/releases)
- [:fontawesome-brands-windows: Windows](https://nextcloud.com/install/#install-clients)
- [:simple-apple: macOS](https://nextcloud.com/install/#install-clients)
- [:simple-linux: Linux](https://nextcloud.com/install/#install-clients)

</details>

</div>

<div class="admonition danger" markdown>
<p class="admonition-title">Peligro</p>

No recomendamos usar la [aplicación de cifrado de extremo a extremo](https://apps.nextcloud.com/apps/end_to_end_encryption) de Nextcloud, ya que puede provocar pérdida de datos; es altamente experimental y no tiene calidad de producción. Por esta razón, no recomendamos proveedores de Nextcloud de terceros.

</div>
