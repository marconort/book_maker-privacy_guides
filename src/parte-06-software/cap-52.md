---
fuente: "upstream/privacyguides.org/docs/frontends.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: "Frontends"
icon: material/flip-to-front
description: Estos frontends de código abierto para varios servicios de internet te permiten acceder al contenido sin JavaScript ni otras molestias.
cover: frontends.webp
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

A veces, los servicios intentarán obligarte a registrarte en una cuenta bloqueando el acceso al contenido con ventanas emergentes molestas. También pueden dejar de funcionar sin JavaScript habilitado. Estos frontends pueden permitirte sortear estas restricciones.

Si eliges autoalojar estos frontends, es importante que haya otras personas usando también tu instancia para que puedas pasar desapercibido. Debes tener cuidado con dónde y cómo los alojas, ya que el uso que hagan otras personas estará vinculado a tu alojamiento.

Cuando utilices una instancia gestionada por otra persona, asegúrate de leer la política de privacidad de esa instancia específica (si está disponible). Sus propietarios pueden modificarla y, por tanto, puede no reflejar la política predeterminada. Algunas instancias tienen direcciones [Tor](cap-26.md) .onion, que pueden otorgar cierta privacidad siempre que tus consultas de búsqueda no contengan información personal identificable.

## Reddit

### Redlib

<div class="admonition recommendation" markdown>

![Redlib logo](assets/images/frontends/redlib.svg){ align=right }

**Redlib** es un frontend de código abierto del sitio web de [Reddit](https://reddit.com) que también se puede autoalojar. Puedes acceder a Redlib a través de una serie de instancias públicas.

[:octicons-repo-16: Repositorio](https://github.com/redlib-org/redlib){ .md-button .md-button--primary }
[:octicons-server-16:](https://github.com/redlib-org/redlib-instances/blob/main/instances.md){ .card-link title="Instancias públicas" }
[:octicons-info-16:](https://github.com/redlib-org/redlib?tab=readme-ov-file#table-of-contents){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/redlib-org/redlib){ .card-link title="Código fuente" }

</div>

<div class="admonition note" markdown>
<p class="admonition-title">Nota</p>

El sitio web de [Old Reddit](https://old.reddit.com) no requiere tanto JavaScript como el nuevo sitio web de Reddit, pero recientemente ha bloqueado el acceso a las direcciones IP reservadas para VPN públicas. Puedes usar Old Reddit junto con el [Onion de Tor](cap-26.md) que se [lanzó en octubre de 2022](https://forum.torproject.org/t/reddit-onion-service-launch/5305) en [https://old.reddittorjg6rue252oqsxryoxengawnmo46qy4kyii5wtqnwfj4ooad.onion](https://old.reddittorjg6rue252oqsxryoxengawnmo46qy4kyii5wtqnwfj4ooad.onion).

</div>

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Redlib es útil si quieres desactivar JavaScript en tu navegador, como [Tor Browser](cap-26.md#navegador-tor) en el nivel de seguridad Más seguro.

</div>

## YouTube

**Nota:** YouTube ha ido implementando gradualmente cambios en su reproductor de vídeo y su API que han frustrado algunos de los métodos utilizados por los frontends de terceros para extraer datos de YouTube. Si experimentas problemas de fiabilidad con un frontend de YouTube, considera probar otro que utilice un método de extracción diferente.

### Invidious

<div class="admonition recommendation" markdown>

![Invidious logo](assets/images/frontends/invidious.svg#only-light){ align=right }
![Invidious logo](assets/images/frontends/invidious-dark.svg#only-dark){ align=right }

**Invidious** es un frontend gratuito y de código abierto para [YouTube](https://youtube.com) que también se puede autoalojar.

Hay una serie de instancias públicas, algunas de las cuales ofrecen un servicio onion de [Tor](cap-26.md) o un eepsite de [I2P](cap-35.md#i2p-the-invisible-internet-project).

[:octicons-home-16: Página principal](https://invidious.io){ .md-button .md-button--primary }
[:octicons-server-16:](https://docs.invidious.io/instances){ .card-link title="Instancias públicas" }
[:octicons-info-16:](https://docs.invidious.io){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/iv-org/invidious){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://invidious.io/donate){ .card-link title="Contribuir" }

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Invidious no proxy los flujos de vídeo de forma predeterminada. Los vídeos vistos a través de Invidious seguirán realizando conexiones directas a los servidores de Google (p. ej., `googlevideo.com`); sin embargo, algunas instancias admiten el proxy de vídeo: simplemente activa *Proxy videos* en los ajustes de la instancia o añade `&local=true` a la URL.

</div>

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Invidious es útil si quieres desactivar JavaScript en tu navegador, como [Tor Browser](cap-26.md#navegador-tor) en el nivel de seguridad Más seguro. No proporciona privacidad por sí mismo, y no recomendamos iniciar sesión en ninguna cuenta.

</div>

### Piped

<div class="admonition recommendation" markdown>

![Piped logo](assets/images/frontends/piped.svg){ align=right }

**Piped** es un frontend gratuito y de código abierto para [YouTube](https://youtube.com) que también se puede autoalojar.

Piped requiere JavaScript para funcionar y hay una serie de instancias públicas.

[:octicons-repo-16: Repositorio](https://github.com/TeamPiped/Piped){ .md-button .md-button--primary }
[:octicons-server-16:](https://github.com/TeamPiped/documentation/blob/main/content/docs/public-instances/index.md){ .card-link title="Instancias públicas" }
[:octicons-info-16:](https://docs.piped.video/docs){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/TeamPiped/Piped){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/TeamPiped/Piped#donations){ .card-link title="Contribuir" }

</details>

</div>

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Piped es útil si quieres usar [SponsorBlock](https://sponsor.ajay.app) sin instalar una extensión. No proporciona privacidad por sí mismo, y no recomendamos iniciar sesión en ninguna cuenta.

</div>

### FreeTube

<div class="admonition recommendation" markdown>

![FreeTube logo](assets/images/frontends/freetube.svg){ align=right }

**FreeTube** es una aplicación de escritorio gratuita y de código abierto para [YouTube](https://youtube.com). FreeTube extrae datos de YouTube utilizando su API integrada basada en [YouTube.js](https://github.com/LuanRT/YouTube.js) o la API de [Invidious](#invidious). Puedes configurar cualquiera de ellas como predeterminada, con la otra sirviendo como alternativa.

Al usar FreeTube, tu lista de suscripciones, listas de reproducción, historial de visualización e historial de búsquedas se guardan localmente en tu dispositivo.

[:octicons-home-16: Página principal](https://freetubeapp.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://freetubeapp.io/privacy.php){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.freetubeapp.io){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/FreeTubeApp/FreeTube){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://liberapay.com/FreeTube){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://freetubeapp.io/#download)
- [:simple-apple: macOS](https://freetubeapp.io/#download)
- [:simple-linux: Linux](https://freetubeapp.io/#download)
- [:simple-flathub: Flathub](https://flathub.org/apps/io.freetubeapp.FreeTube)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al usar FreeTube, tu dirección IP puede seguir siendo conocida por YouTube, [Invidious](https://instances.invidious.io) o [SponsorBlock](https://sponsor.ajay.app) dependiendo de tu configuración. Considera usar una [VPN](cap-17-anexo.md) o [Tor](cap-26.md) si tu [modelo de amenazas](cap-02.md) requiere ocultar tu dirección IP.

</div>

Por defecto, FreeTube bloquea todos los anuncios de YouTube. Además, FreeTube se integra opcionalmente con [SponsorBlock](https://sponsor.ajay.app) para ayudarte a saltar segmentos de vídeo patrocinados.

### LibreTube (Android)

<div class="admonition recommendation" markdown>

![LibreTube logo](assets/images/frontends/libretube.svg#only-light){ align=right }
![LibreTube logo](assets/images/frontends/libretube-dark.svg#only-dark){ align=right }

**LibreTube** es una aplicación gratuita y de código abierto para Android de [YouTube](https://youtube.com) que utiliza la API de [Piped](#piped).

Tu lista de suscripciones y tus listas de reproducción se guardan localmente en tu dispositivo Android.

[:octicons-home-16: Página principal](https://libretube.dev){ .md-button .md-button--primary }
[:octicons-eye-16:](https://github.com/libre-tube/LibreTube/blob/master/PRIVACY_POLICY.md){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://libretube.dev/#faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/libre-tube/LibreTube){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/libre-tube/LibreTube#donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-github: GitHub](https://github.com/libre-tube/LibreTube/releases)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al usar LibreTube, tu dirección IP será visible para YouTube, [Piped](https://github.com/TeamPiped/Piped/wiki/Instances) o [SponsorBlock](https://sponsor.ajay.app) dependiendo de tu configuración. Considera usar una [VPN](cap-17-anexo.md) o [Tor](cap-26.md) si tu [modelo de amenazas](cap-02.md) requiere ocultar tu dirección IP.

</div>

Por defecto, LibreTube bloquea todos los anuncios de YouTube. Además, LibreTube utiliza [SponsorBlock](https://sponsor.ajay.app) para ayudarte a saltar segmentos de vídeo patrocinados. Puedes configurar completamente los tipos de segmentos que SponsorBlock saltará, o desactivarlo por completo. También hay un botón en el propio reproductor de vídeo para desactivarlo en un vídeo específico si lo deseas.

### NewPipe (Android)

<div class="admonition recommendation annotate" markdown>

![NewPipe logo](assets/images/frontends/newpipe.svg){ align=right }

**NewPipe** es una aplicación gratuita y de código abierto para Android de [YouTube](https://youtube.com), [SoundCloud](https://soundcloud.com), [media.ccc.de](https://media.ccc.de), [Bandcamp](https://bandcamp.com) y [PeerTube](https://joinpeertube.org) (1).

Tu lista de suscripciones y tus listas de reproducción se guardan localmente en tu dispositivo Android.

[:octicons-home-16: Página principal](https://newpipe.net){ .md-button .md-button--primary }
[:octicons-eye-16:](https://newpipe.net/legal/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://newpipe.net/FAQ){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/TeamNewPipe/NewPipe){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://newpipe.net/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-github: GitHub](https://github.com/TeamNewPipe/NewPipe/releases)

</details>

</div>

1. La instancia predeterminada es [FramaTube](https://framatube.org), sin embargo se pueden añadir más a través de **Ajustes** → **Contenido** → **Instancias de PeerTube**.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al usar NewPipe, tu dirección IP será visible para los proveedores de vídeo utilizados. Considera usar una [VPN](cap-17-anexo.md) o [Tor](cap-26.md) si tu [modelo de amenazas](cap-02.md) requiere ocultar tu dirección IP.

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

Solo consideramos frontends si para una plataforma se cumple alguna de las siguientes condiciones:

- Normalmente solo accesibles con JavaScript habilitado.
- Normalmente solo accesibles con una cuenta.
- Bloquean el acceso desde [VPN](cap-17-anexo.md) comerciales.

Los frontends recomendados...

- Deben ser software de código abierto.
- Deben ser autoalojables.
- Deben proporcionar todas las funciones básicas del sitio web disponibles para usuarios anónimos.
