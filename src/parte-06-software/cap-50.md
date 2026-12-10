---
fuente: "upstream/privacyguides.org/docs/file-sharing.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Compartir y sincronizar archivos
icon: material/share-variant
description: Descubre cómo compartir tus archivos de forma privada entre tus dispositivos, con tus amigos y familiares, o de forma anónima en línea.
cover: file-sharing.webp
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Descubre cómo compartir tus archivos de forma privada entre tus dispositivos, con tus amigos y familiares, o de forma anónima en línea.

## Compartir archivos

Si ya utilizas [Proton Drive](cap-36.md#proton-drive)[^1] o tienes una suscripción Premium de [Bitwarden](cap-08.md#bitwarden)[^2], considera usar las capacidades de compartición de archivos que cada uno ofrece, ambas con cifrado de extremo a extremo. En caso contrario, las opciones independientes listadas aquí garantizan que los archivos que compartes no sean leídos por un servidor remoto.

### Send

<div class="admonition recommendation" markdown>

![Send logo](assets/images/file-sharing-sync/send.svg){ align=right }

**Send** es una bifurcación del servicio discontinuado Firefox Send de Mozilla que te permite enviar archivos a otras personas mediante un enlace. Los archivos se cifran en tu dispositivo para que el servidor no pueda leerlos, y también pueden protegerse opcionalmente con contraseña. El mantenedor de Send aloja una [instancia pública](https://send.vis.ee). Puedes usar otras instancias públicas, o puedes alojar Send tú mismo.

[:octicons-home-16: Página principal](https://send.vis.ee){ .md-button .md-button--primary }
[:octicons-server-16:](https://github.com/timvisee/send-instances){ .card-link title="Instancias públicas"}
[:octicons-info-16:](https://github.com/timvisee/send#readme){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/timvisee/send){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/timvisee){ .card-link title="Contribuir" }

</details>

</div>

Send se puede usar a través de su interfaz web o mediante el CLI [ffsend](https://github.com/timvisee/ffsend). Si estás familiarizado con la línea de comandos y envías archivos con frecuencia, te recomendamos usar el cliente CLI para evitar el cifrado basado en JavaScript. Puedes especificar la opción `--host` para usar un servidor específico:

```bash
ffsend upload --host https://send.vis.ee/ FILE
```

### OnionShare

<div class="admonition recommendation" markdown>

![OnionShare logo](assets/images/file-sharing-sync/onionshare.svg){ align=right }

**OnionShare** es una herramienta de código abierto que te permite compartir un archivo de cualquier tamaño de forma segura y [:material-incognito: anónima](cap-03.md#anonimato-frente-a-privacidad){ .pg-purple }. Funciona iniciando un servidor web accesible como un servicio onion de Tor, con una URL impredecible que puedes compartir con los destinatarios para descargar o enviar archivos.

[:octicons-home-16: Página principal](https://onionshare.org){ .md-button .md-button--primary }
[:simple-torbrowser:](http://lldan5gahapx5k7iafb3s4ikijc4ni7gx5iywdflkba5y2ezyg6sjgyd.onion){ .card-link title="Servicio onion" }
[:octicons-info-16:](https://docs.onionshare.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/onionshare/onionshare){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://onionshare.org/#download)
- [:simple-apple: macOS](https://onionshare.org/#download)
- [:simple-linux: Linux](https://onionshare.org/#download)
- [:simple-flathub: Flathub](https://flathub.org/apps/org.onionshare.OnionShare)

</details>

</div>

OnionShare ofrece la opción de conectarse a través de [puentes de Tor](https://docs.onionshare.org/2.6.2/en/tor.html#automatic-censorship-circumvention) para eludir la [:material-close-outline: censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }.

### Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

- No debe almacenar datos descifrados en un servidor remoto.
- Debe ser software de código abierto.
- Debe tener clientes para Linux, macOS y Windows, o bien una interfaz web.

## Sincronización de archivos

### Syncthing (P2P)

<div class="admonition recommendation" markdown>

![Syncthing logo](assets/images/file-sharing-sync/syncthing.svg){ align=right }

**Syncthing** es una utilidad de código abierto de sincronización continua de archivos entre pares. Se utiliza para sincronizar archivos entre dos o más dispositivos a través de la red local o internet. Syncthing no utiliza un servidor centralizado; utiliza el [Protocolo de Intercambio de Bloques](https://docs.syncthing.net/specs/bep-v1.html#bep-v1) para transferir datos entre dispositivos. Todos los datos se cifran mediante TLS.

[:octicons-home-16: Página principal](https://syncthing.net){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.syncthing.net){ .card-link title=Documentación}
[:octicons-code-16:](https://github.com/syncthing){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://syncthing.net/donations){ .card-link title=Contribuir }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://syncthing.net/downloads)
- [:simple-apple: macOS](https://syncthing.net/downloads)
- [:simple-linux: Linux](https://syncthing.net/downloads)
- [:simple-freebsd: FreeBSD](https://syncthing.net/downloads)

</details>

</div>

### Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

#### Requisitos mínimos

- No debe requerir un servidor remoto/de terceros en la nube.
- Debe ser software de código abierto.
- Debe tener clientes para Linux, macOS y Windows, o bien una interfaz web.

#### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto de esta categoría. Nuestras recomendaciones pueden no incluir todas o alguna de estas funcionalidades, pero las que sí las incluyen pueden clasificarse mejor que otras en esta página.

- Debería tener clientes móviles para iOS y Android que al menos admitan vistas previas de documentos.
- Debería admitir copias de seguridad de fotos desde iOS y Android, y opcionalmente admitir la sincronización de archivos y carpetas en Android.

[^1]: Proton Drive te permite [compartir archivos o carpetas](https://proton.me/support/drive-shareable-link) generando un enlace público compartible o enviando un enlace único a una dirección de correo electrónico designada. Los enlaces públicos se pueden proteger con contraseña, establecer para que caduquen y revocarse por completo, mientras que los enlaces compartidos por correo electrónico pueden tener permisos personalizados y revocarse igualmente. Según la [política de privacidad](https://proton.me/drive/privacy-policy) de Proton Drive, el contenido de los archivos, los nombres de archivos y carpetas y las vistas previas en miniatura están cifrados de extremo a extremo.
[^2]: Con una suscripción [premium](https://bitwarden.com/help/about-bitwarden-plans/#compare-personal-plans), [Bitwarden Send](https://bitwarden.com/products/send) te permite compartir archivos y texto de forma segura con [cifrado de extremo a extremo](https://bitwarden.com/help/send-encryption). Se puede exigir una [contraseña](https://bitwarden.com/help/send-privacy/#send-passwords) junto con el enlace de Send. Bitwarden Send también ofrece [eliminación automática](https://bitwarden.com/help/send-lifespan).
