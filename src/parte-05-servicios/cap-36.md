---
fuente: "upstream/privacyguides.org/docs/cloud.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Los mejores proveedores de almacenamiento en la nube privados y seguros"
titulo: "Almacenamiento en la nube"
icon: material/file-cloud
descripcion: Muchos proveedores de almacenamiento en la nube requieren tu confianza de que no mirarán tus archivos. ¡Estas son alternativas privadas!
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }
- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Muchos **proveedores de almacenamiento en la nube** requieren tu plena confianza de que no mirarán tus archivos. Las alternativas listadas a continuación eliminan la necesidad de confianza implementando cifrado de extremo a extremo seguro.

Si estas alternativas no se ajustan a tus necesidades, sugerimos que investigues usar software de cifrado como [Cryptomator](cap-44.md#cryptomator-nube) con otro proveedor de nube. Usar Cryptomator junto con **cualquier** proveedor de nube (incluyendo estos) puede ser una buena idea para reducir el riesgo de fallos de cifrado en los clientes nativos de un proveedor.

<details class="admonition info" markdown>
<summary>¿Buscas Nextcloud?</summary>

Para lectores más técnicos, Nextcloud sigue siendo una herramienta [recomendada](cap-59.md#nextcloud) para autoalojar un conjunto de gestión de archivos; sin embargo, actualmente no recomendamos proveedores de almacenamiento Nextcloud de terceros, porque [no recomendamos](https://discuss.privacyguides.net/t/dont-recommend-nextcloud-e2ee/10352/29) la funcionalidad E2EE incorporada de Nextcloud para usuarios domésticos.

</details>

## Proton Drive

<div class="admonition recommendation" markdown>

![Logo de Proton Drive](assets/images/cloud/protondrive.svg){ align=right }

**Proton Drive** es un proveedor de almacenamiento en la nube cifrado del popular proveedor de correo cifrado [Proton Mail](cap-14.md#proton-mail).

El almacenamiento inicial gratuito está limitado a 2 GB, pero con la finalización de [ciertos pasos](https://proton.me/support/more-free-storage-existing-users), se puede obtener almacenamiento adicional hasta 5 GB.

[:octicons-home-16: Página principal](https://proton.me/drive){ .md-button .md-button--primary }
[:octicons-eye-16:](https://proton.me/drive/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://proton.me/support/drive){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ProtonMail/WebClients){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=me.proton.android.drive)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1509667851)
- [:fontawesome-brands-windows: Windows](https://proton.me/drive/download)
- [:simple-apple: macOS](https://proton.me/drive/download)

</details>

</div>

La aplicación web de Proton Drive fue auditada independientemente por Securitum en [2021](https://proton.me/community/open-source), y sus aplicaciones Android e iOS fueron sometidas a auditorías de seguridad independientes por la misma empresa en [2022](https://proton.me/blog/drive-mobile-apps-open-source). Los informes de auditoría están disponibles públicamente.

## Tresorit

<div class="admonition recommendation" markdown>

![Logo de Tresorit](assets/images/cloud/tresorit.svg){ align=right }

**Tresorit** es un proveedor de almacenamiento en la nube cifrado suizo-húngaro fundado en 2011. Tresorit es propiedad de Swiss Post, el servicio postal nacional de Suiza.

[:octicons-home-16: Página principal](https://tresorit.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://tresorit.com/legal/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.tresorit.com){ .card-link title="Documentación" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.tresorit.mobile)
- [:simple-appstore: App Store](https://apps.apple.com/app/id722163232)
- [:fontawesome-brands-windows: Windows](https://tresorit.com/download)
- [:simple-apple: macOS](https://tresorit.com/download)
- [:simple-linux: Linux](https://tresorit.com/download)

</details>

</div>

Tresorit ha recibido una serie de auditorías de seguridad independientes:

- [2022](https://tresorit.com/blog/tresorit-receives-iso-27001-certification): Certificación de cumplimiento [ISO/IEC 27001:2013](https://certipedia.com/quality_marks/9108644476)[^1] por TÜV Rheinland InterCert Kft
- [2021](https://tresorit.com/blog/fresh-penetration-testing-confirms-tresorit-security): Pruebas de penetración por Computest
    - Esta revisión evaluó la seguridad del cliente web de Tresorit, la aplicación Android, la aplicación Windows, y la infraestructura asociada.
    - Computest descubrió dos vulnerabilidades que han sido resueltas.
- [2019](https://tresorit.com/blog/ernst-young-review-verifies-tresorits-security-architecture): Pruebas de penetración por Ernst & Young.
    - Esta revisión analizó el código fuente completo de Tresorit y validó que la implementación coincide con los conceptos descritos en el [documento técnico](https://prodfrontendcdn.azureedge.net/202208011608/tresorit-encryption-whitepaper.pdf) de Tresorit.
    - Ernst & Young además probó los clientes web, móvil y de escritorio. Concluyeron:

      > Los resultados de las pruebas no encontraron desviación de las afirmaciones de confidencialidad de datos de Tresorit.

[^1]: El cumplimiento de [ISO/IEC 27001](https://es.wikipedia.org/wiki/ISO/IEC_27001):2013 se relaciona con el [sistema de gestión de seguridad de la información](https://es.wikipedia.org/wiki/Gesti%C3%B3n_de_la_seguridad_de_la_informaci%C3%B3n) de la empresa y cubre las ventas, desarrollo, mantenimiento y soporte de sus servicios en la nube.

## Peergos

<div class="admonition recommendation" markdown>

![Logo de Peergos](assets/images/cloud/peergos.svg){ align=right }

**Peergos** es un protocolo descentralizado y plataforma de código abierto para almacenamiento, redes sociales y aplicaciones. Proporciona un espacio seguro y privado donde los usuarios pueden almacenar, compartir, ver y editar sus fotos, vídeos, documentos, etc.

Peergos asegura tus archivos con E2EE resistente a la computación cuántica y asegura que todos los datos sobre tus archivos permanezcan privados. También es [autoalojable](https://book.peergos.org/features/self).

[:octicons-home-16: Página principal](https://peergos.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://peergos.net/privacy.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://book.peergos.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Peergos/Peergos){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/peergos/peergos#support){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=peergos.android)
- [:simple-github: GitHub](https://github.com/Peergos/web-ui/releases)
- [:fontawesome-brands-windows: Windows](https://peergos.org/download#windows)
- [:simple-apple: macOS](https://peergos.org/download#macos)
- [:simple-linux: Linux](https://peergos.org/download#linux)
- [:octicons-browser-16: Web](https://peergos.net)

</details>

</div>

Peergos está construido sobre el [Sistema de Archivos Interplanetario (IPFS)](https://ipfs.tech), una arquitectura peer-to-peer que protege contra la [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }.

El cliente, el servidor y la interfaz de línea de comandos de Peergos se ejecutan desde el mismo binario. Además, Peergos incluye un [motor de sincronización](https://book.peergos.org/features/sync) (accesible vía las aplicaciones nativas) para sincronizar bidireccionalmente una carpeta local con una carpeta de Peergos, y un [puente webdav](https://book.peergos.org/features/webdav) para permitir que otras aplicaciones accedan a tu almacenamiento Peergos. Puedes consultar la documentación de Peergos para una visión general completa de sus numerosas funciones.

Peergos fue [auditado](https://peergos.org/posts/security-audit-2024) en noviembre de 2024 por Radically Open Security y todos los problemas fueron corregidos. Anteriormente fue [auditado](https://cure53.de/pentest-report_peergos.pdf) por Cure53 en junio de 2019, y todos los problemas encontrados fueron posteriormente corregidos.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- Debe imponer E2EE.
- Debe ofrecer un plan gratuito o período de prueba para probar.
- Debe admitir autenticación multifactor TOTP o FIDO2, o inicios de sesión con clave de paso (passkey).
- Debe ofrecer una interfaz web que admita funcionalidad básica de gestión de archivos.
- Debe permitir exportaciones fáciles de todos los archivos/documentos.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Los clientes deberían ser de código abierto.
- Los clientes deberían ser auditados en su totalidad por una tercera parte independiente.
- Debería ofrecer clientes nativos para Linux, Android, Windows, macOS e iOS.
    - Estos clientes deberían integrarse con las herramientas nativas del sistema operativo para proveedores de almacenamiento en la nube, como la integración con la aplicación Archivos en iOS, o la funcionalidad DocumentsProvider en Android.
- Debería admitir compartir archivos fácilmente con otros usuarios.
- Debería ofrecer al menos funcionalidad básica de vista previa y edición de archivos en la interfaz web.
