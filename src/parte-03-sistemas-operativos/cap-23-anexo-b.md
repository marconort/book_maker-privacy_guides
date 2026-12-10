---
fuente: "upstream/privacyguides.org/docs/android/general-apps.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Aplicaciones generales"
descripcion: Las aplicaciones listadas aquí son exclusivas de Android y mejoran o reemplazan específicamente funcionalidades clave del sistema.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

Recomendamos una amplia variedad de aplicaciones Android en todo este sitio. Las aplicaciones listadas aquí son exclusivas de Android y mejoran o reemplazan específicamente funcionalidades clave del sistema.

## Shelter

Si tu dispositivo tiene Android 15 o superior, recomendamos usar la función nativa [Espacio privado](cap-22.md#espacio-privado) en su lugar, que proporciona casi la misma funcionalidad sin necesidad de depositar confianza y conceder permisos poderosos a una aplicación de terceros.

<div class="admonition recommendation" markdown>

![Logo de Shelter](../assets/images/android/shelter.svg){ align=right }

**Shelter** es una aplicación que te ayuda a aprovechar la funcionalidad de Perfil de trabajo de Android para aislar o duplicar aplicaciones en tu dispositivo.

Shelter admite el bloqueo de búsqueda de contactos entre perfiles y el compartir archivos entre perfiles a través del gestor de archivos predeterminado ([DocumentsUI](https://source.android.com/devices/architecture/modular-system/documentsui)).

[:octicons-repo-16: Repositorio](https://gitea.angry.im/PeterCxy/Shelter#shelter){ .md-button .md-button--primary }
[:octicons-code-16:](https://gitea.angry.im/PeterCxy/Shelter){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://patreon.com/PeterCxy){ .card-link title="Contribuir" }

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al usar Shelter, estás depositando confianza completa en su desarrollador, ya que Shelter actúa como [Administrador del dispositivo](https://developer.android.com/guide/topics/admin/device-admin) para crear el Perfil de trabajo, y tiene acceso extenso a los datos almacenados dentro del Perfil de trabajo.

</div>

Shelter se recomienda sobre [Insular](https://secure-system.gitlab.io/Insular) e [Island](https://github.com/oasisfeng/island) ya que admite [bloqueo de búsqueda de contactos](https://secure-system.gitlab.io/Insular/faq.html).

## Secure Camera

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-search: Exposición pública](cap-03.md#limitar-la-informacion-publica){ .pg-green }

<div class="admonition recommendation" markdown>

![Logo de Secure Camera](../assets/images/android/secure_camera.svg#only-light){ align=right }
![Logo de Secure Camera](../assets/images/android/secure_camera-dark.svg#only-dark){ align=right }

**Secure Camera** es una aplicación de cámara centrada en la privacidad y la seguridad que puede capturar imágenes, vídeos y códigos QR. Las extensiones de proveedor de CameraX (Retrato, HDR, Night Sight, Retoque facial y Auto) también son compatibles en los dispositivos disponibles.

[:octicons-repo-16: Repositorio](https://github.com/GrapheneOS/Camera#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://grapheneos.org/usage#camera){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/GrapheneOS/Camera){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://grapheneos.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=app.grapheneos.camera.play)
- [:simple-github: GitHub](https://github.com/GrapheneOS/Camera/releases)
- [:material-cube-outline: GrapheneOS App Store](https://github.com/GrapheneOS/Apps/releases)

</details>

</div>

Las principales características de privacidad incluyen:

- Eliminación automática de metadatos [Exif](https://es.wikipedia.org/wiki/Exchangeable_image_file_format) (habilitada por defecto)
- Uso de la nueva API [Media](https://developer.android.com/training/data-storage/shared/media), por lo tanto no se requieren [permisos de almacenamiento](https://developer.android.com/training/data-storage)
- No se requiere permiso de micrófono a menos que quieras grabar sonido

<div class="admonition note" markdown>
<p class="admonition-title">Nota</p>

Los metadatos no se eliminan actualmente de los archivos de vídeo, pero está planificado.

Los metadatos de orientación de imagen no se eliminan. Si habilitas la ubicación (en Secure Camera) eso **tampoco** se eliminará. Si quieres eliminar eso más tarde necesitarás usar una aplicación externa como [ExifEraser](cap-53.md#exiferaser-android).

</div>

## Secure PDF Viewer

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

<div class="admonition recommendation" markdown>

![Logo de Secure PDF Viewer](../assets/images/android/secure_pdf_viewer.svg#only-light){ align=right }
![Logo de Secure PDF Viewer](../assets/images/android/secure_pdf_viewer-dark.svg#only-dark){ align=right }

**Secure PDF Viewer** es un visor de PDF basado en [pdf.js](https://es.wikipedia.org/wiki/PDF.js) que no requiere ningún permiso. El PDF se alimenta en un [WebView](https://developer.android.com/guide/webapps/webview) [aislado (sandboxed)](https://es.wikipedia.org/wiki/Sandbox_(desarrollo_de_software)). Esto significa que no requiere permiso directamente para acceder a contenido o archivos.

Se utiliza [Content-Security-Policy](https://es.wikipedia.org/wiki/Content_Security_Policy) para asegurar que las propiedades de JavaScript y estilo dentro del WebView sean contenido completamente estático.

[:octicons-repo-16: Repositorio](https://github.com/GrapheneOS/PdfViewer#readme){ .md-button .md-button--primary }
[:octicons-code-16:](https://github.com/GrapheneOS/PdfViewer){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://grapheneos.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=app.grapheneos.pdfviewer.play)
- [:simple-github: GitHub](https://github.com/GrapheneOS/PdfViewer/releases)
- [:material-cube-outline: GrapheneOS App Store](https://github.com/GrapheneOS/Apps/releases)

</details>

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- Las aplicaciones en esta página no deben ser aplicables a ninguna otra categoría de software en el sitio.
- Las aplicaciones generales deberían extender o reemplazar la funcionalidad básica del sistema.
- Las aplicaciones deberían recibir actualizaciones y mantenimiento regulares.
