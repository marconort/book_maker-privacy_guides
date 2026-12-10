---
fuente: "upstream/privacyguides.org/docs/self-hosting/index.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Autoalojamiento
meta_title: "Software y servicios de autoalojamiento - Privacy Guides"
description: Para nuestros lectores más técnicos, el software y los servicios autoalojados pueden proporcionar garantías de privacidad adicionales, ya que tienes el control máximo sobre tus datos.
cover: router.webp
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

El **autoalojamiento** de software y servicios puede ser una forma de lograr un mayor nivel de privacidad a través de la soberanía digital, en particular la independencia de los servidores en la nube controlados por los desarrolladores o proveedores de productos. Por autoalojamiento entendemos alojar aplicaciones y datos en tu propio hardware.

Autoalojar tus propias soluciones requiere conocimientos técnicos avanzados y una comprensión profunda de los riesgos asociados. Al convertirte en el anfitrión de ti mismo y posiblemente de otras personas, asumes responsabilidades que de otro modo no tendrías. Autoalojar software de privacidad de forma inadecuada puede dejarte en peor situación que usar, por ejemplo, un proveedor de servicios cifrado de extremo a extremo, por lo que es mejor evitarlo si aún no te sientes cómodo haciéndolo.

## :material-dns: Filtrado DNS

<div class="grid cards" markdown>

- ![AdGuard Home logo](../assets/images/self-hosting/adguard-home.svg){ .twemoji loading=lazy } [AdGuard Home](cap-57.md#adguard-home)
- ![Pi-Hole logo](../assets/images/self-hosting/pi-hole.svg){ .twemoji loading=lazy } [Pi-Hole](cap-57.md#pi-hole)

</div>

[Más información :material-arrow-right-drop-circle:](cap-57.md)

## :material-email: Servidores de correo electrónico

<div class="grid cards" markdown>

- ![Stalwart logo](../assets/images/self-hosting/stalwart.svg){ .twemoji loading=lazy } [Stalwart](cap-58.md#stalwart)
- ![Mailcow logo](../assets/images/self-hosting/mailcow.svg){ .twemoji loading=lazy } [Mailcow](cap-58.md#mailcow)
- ![Mail-in-a-Box logo](../assets/images/self-hosting/mail-in-a-box.svg){ .twemoji loading=lazy } [Mail-in-a-Box](cap-58.md#mail-in-a-box)

</div>

[Más información :material-arrow-right-drop-circle:](cap-58.md)

## :material-file-multiple-outline: Gestión de archivos

<div class="grid cards" markdown>

- ![PhotoPrism logo](../assets/images/self-hosting/photoprism.svg){ .twemoji loading=lazy } [PhotoPrism](cap-59.md#photoprism)
- ![FreedomBox logo](../assets/images/self-hosting/freedombox.svg){ .twemoji loading=lazy } [FreedomBox](cap-59.md#freedombox)
- ![Nextcloud logo](../assets/images/self-hosting/nextcloud.svg){ .twemoji loading=lazy } [Nextcloud](cap-59.md#nextcloud)

</div>

[Más información :material-arrow-right-drop-circle:](cap-59.md)

## :material-form-textbox-password: Gestión de contraseñas

### Vaultwarden

<div class="admonition recommendation" markdown>

![Vaultwarden logo](../assets/images/self-hosting/vaultwarden.svg#only-light){ align=right }
![Vaultwarden logo](../assets/images/self-hosting/vaultwarden-dark.svg#only-dark){ align=right }

**Vaultwarden** es una implementación alternativa del servidor de sincronización de [Bitwarden](cap-08.md#bitwarden) escrita en Rust y compatible con los clientes oficiales de Bitwarden, perfecta para el despliegue autoalojado cuando ejecutar el [servicio oficial](https://github.com/bitwarden/server), que consume muchos recursos, podría no ser lo ideal.

[:octicons-repo-16: Repositorio](https://github.com/dani-garcia/vaultwarden#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/dani-garcia/vaultwarden/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/dani-garcia/vaultwarden){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/dani-garcia){ .card-link title="Contribuir" }

</div>

## :material-account-supervisor-circle-outline: Redes sociales

Autoalojar tu propia instancia de un software de red social puede ayudar a sortear la posible [censura a nivel de servidor](cap-33.md#resistencia-a-la-censura) por parte del administrador o el equipo administrador de un servidor público.

### Mastodon

<div class="admonition recommendation" markdown>

![Mastodon logo](../assets/images/social-networks/mastodon.svg){ align=right }

**Mastodon** es una red social basada en protocolos web abiertos y software libre y de código abierto. Utiliza el protocolo descentralizado **:simple-activitypub: ActivityPub**.

[:octicons-home-16:](https://joinmastodon.org){ .card-link title="Página principal" }
[:octicons-info-16:](https://docs.joinmastodon.org/admin/prerequisites){ .card-link title="Documentación de administración" }

</div>

Mastodon [se integra con la red Tor](https://docs.joinmastodon.org/admin/optional/tor) para escenarios aún más extremos en los que incluso tu proveedor de alojamiento subyacente está sujeto a censura, pero esto puede limitar quién puede acceder a tu contenido a solo otros servidores que se integren con Tor (como la mayoría de los demás servicios ocultos).

Mastodon se beneficia enormemente de una gran y activa comunidad de autoalojamiento, y su administración está ampliamente documentada. Si bien muchas otras plataformas de ActivityPub pueden requerir amplios conocimientos técnicos para ejecutarlas y solucionar problemas, Mastodon tiene versiones muy estables y probadas, y generalmente puede ejecutarse de forma segura sin problemas por cualquier persona que pueda usar la línea de comandos de Linux y seguir instrucciones paso a paso.

### Element

<div class="admonition recommendation" markdown>

![Element logo](../assets/images/social-networks/element.svg){ align=right }

**Element** es el cliente insignia del protocolo **:simple-matrix: Matrix**, un estándar abierto que permite la comunicación descentralizada mediante salas de chat federadas.

[:octicons-home-16:](https://element.io){ .card-link title="Página principal" }
[:octicons-info-16:](https://element-hq.github.io/synapse/latest){ .card-link title="Documentación de administración" }
[:octicons-code-16:](https://github.com/element-hq){ .card-link title="Código fuente" }

</div>

## :material-flip-to-front: Frontends

Autoalojar tu propia instancia de un frontend basado en web puede ayudarte a sortear los límites de velocidad que puedes encontrar en instancias públicas de mucho tráfico. Es importante que haya otras personas usando también tu instancia para que puedas pasar desapercibido. Debes tener cuidado con dónde y cómo la alojas, ya que el uso que hagan otras personas estará vinculado a tu alojamiento.

<div class="grid cards" markdown>

- ![Redlib logo](../assets/images/frontends/redlib.svg){ .lg .middle .twemoji } [**Redlib (Reddit)**](cap-52.md#redlib)

    ---

    [:octicons-info-16:](https://github.com/redlib-org/redlib#deployment){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/redlib-org/redlib){ .card-link title="Código fuente" }

- ![Invidious logo](../assets/images/frontends/invidious.svg#only-light){ .twemoji }![Invidious logo](../assets/images/frontends/invidious-dark.svg#only-dark){ .twemoji } [**Invidious (YouTube)**](cap-52.md#invidious)

    ---

    [:octicons-home-16:](https://invidious.io){ .card-link title="Página principal" }
    [:octicons-info-16:](https://docs.invidious.io/installation){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/iv-org/invidious){ .card-link title="Código fuente" }

- ![Piped logo](../assets/images/frontends/piped.svg){ .twemoji } [**Piped (YouTube)**](cap-52.md#piped)

    ---

    [:octicons-info-16:](https://docs.piped.video/docs/self-hosting){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/TeamPiped/Piped){ .card-link title="Código fuente" }

</div>

## Más herramientas...

Las recomendaciones de herramientas en otras categorías del sitio web también ofrecen una opción autoalojada, por lo que podrías considerar esto si confías en tu capacidad para alojar el software después de leer su documentación.

<div class="grid cards" markdown>

- ![Peergos logo](../assets/images/cloud/peergos.svg){ .twemoji } [**Peergos**](cap-36.md#peergos)

    ---

    [:octicons-home-16:](https://peergos.org){ .card-link title="Página principal" }
    [:octicons-info-16:](https://github.com/peergos/peergos#usage---running-locally-to-log-in-to-another-instance){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/Peergos/Peergos){ .card-link title="Código fuente" }

- ![Addy.io logo](../assets/images/email-aliasing/addy.svg){ .twemoji } [**Addy.io**](cap-15.md#addyio)

    ---

    [:octicons-home-16:](https://addy.io){ .card-link title="Página principal" }
    [:octicons-info-16:](https://addy.io/self-hosting){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/anonaddy){ .card-link title="Código fuente" }

- ![SimpleLogin logo](../assets/images/email-aliasing/simplelogin.svg){ .twemoji } [**SimpleLogin**](cap-15.md#simplelogin)

    ---

    [:octicons-home-16:](https://addy.io){ .card-link title="Página principal" }
    [:octicons-info-16:](https://github.com/simple-login/app#prerequisites){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/simple-login){ .card-link title="Código fuente" }

- ![Ente logo](../assets/images/photo-management/ente.svg){ .twemoji } [**Ente Photos**](cap-40.md#ente-photos)

    ---

    [:octicons-home-16:](https://ente.com){ .card-link title="Página principal" }
    [:octicons-info-16:](https://ente.com/help/self-hosting/){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/ente-io/ente){ .card-link title="Código fuente" }

- ![CryptPad logo](../assets/images/document-collaboration/cryptpad.svg){ .twemoji } [**CryptPad**](cap-49.md#cryptpad)

    ---

    [:octicons-home-16:](https://cryptpad.fr){ .card-link title="Página principal" }
    [:octicons-info-16:](https://docs.cryptpad.org/en/admin_guide/index.html){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/xwiki-labs/cryptpad){ .card-link title="Código fuente" }

- ![Send logo](../assets/images/file-sharing-sync/send.svg){ .twemoji } [**Send**](cap-50.md#send)

    ---

    [:octicons-home-16:](https://send.vis.ee){ .card-link title="Página principal" }
    [:octicons-info-16:](https://github.com/timvisee/send/blob/master/docs/deployment.md){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/timvisee/send){ .card-link title="Código fuente" }

- ![LibreTranslate logo](../assets/images/language-tools/libretranslate.png){ .twemoji } [**LibreTranslate**](cap-54.md#libretranslate)

    ---

    [:octicons-home-16:](https://libretranslate.com){ .card-link title="Página principal" }
    [:octicons-info-16:](https://docs.libretranslate.com){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/LibreTranslate/LibreTranslate){ .card-link title="Código fuente" }

- ![Miniflux logo](../assets/images/news-aggregators/miniflux.svg#only-light){ .twemoji }![Miniflux logo](../assets/images/news-aggregators/miniflux-dark.svg#only-dark){ .twemoji } [**Miniflux**](cap-42.md#miniflux)

    ---

    [:octicons-home-16:](https://miniflux.app){ .card-link title="Página principal" }
    [:octicons-info-16:](https://miniflux.app/docs/index.html#administration-guide){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/miniflux/v2){ .card-link title="Código fuente" }

- ![Standard Notes logo](../assets/images/notebooks/standard-notes.svg){ .twemoji } [**Standard Notes**](cap-47.md#standard-notes)

    ---

    [:octicons-home-16:](https://standardnotes.com){ .card-link title="Página principal" }
    [:octicons-info-16:](https://standardnotes.com/help/47/can-i-self-host-standard-notes){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/standardnotes){ .card-link title="Código fuente" }

- ![PrivateBin logo](../assets/images/pastebins/privatebin.svg){ .twemoji } [**PrivateBin**](cap-51.md#privatebin)

    ---

    [:octicons-home-16:](https://privatebin.info){ .card-link title="Página principal" }
    [:octicons-info-16:](https://github.com/PrivateBin/PrivateBin/blob/master/doc/Installation.md){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/PrivateBin/PrivateBin){ .card-link title="Código fuente" }

- ![Paaster logo](../assets/images/pastebins/paaster.svg){ .twemoji } [**Paaster**](cap-51.md#paaster)

    ---

    [:octicons-home-16:](https://paaster.io){ .card-link title="Página principal" }
    [:octicons-info-16:](https://github.com/WardPearce/paaster#deployment){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/WardPearce/paaster){ .card-link title="Código fuente" }

- ![SimpleX Chat logo](../assets/images/messengers/simplex.svg){ .twemoji } [**SimpleX Chat**](cap-32.md#simplex-chat)

    ---

    [:octicons-home-16:](https://simplex.chat){ .card-link title="Página principal" }
    [:octicons-info-16:](https://simplex.chat/docs/server.html){ .card-link title="Documentación de administración" }
    [:octicons-code-16:](https://github.com/simplex-chat){ .card-link title="Código fuente" }

</div>
