---
fuente: "upstream/privacyguides.org/docs/email-clients.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Clientes de correo electrónico"
icon: material/email-open
descripcion: Estos clientes de correo respetan la privacidad y admiten el cifrado de correo OpenPGP.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

Los **clientes de correo** que recomendamos admiten tanto [OpenPGP](cap-44.md#openpgp) como autenticación robusta como [Open Authorization (OAuth)](cap-05.md#iniciar-sesion-con-oauth). OAuth te permite usar [Autenticación Multifactor](cap-09.md) para evitar el robo de cuentas.

<details class="warning" markdown>
<summary>El correo electrónico no proporciona secreto hacia adelante</summary>

Al usar tecnología de cifrado de extremo a extremo (E2EE) como OpenPGP, el correo electrónico seguirá teniendo [algunos metadatos](cap-13.md#vision-general-de-los-metadatos-del-correo-electronico) que no están cifrados en la cabecera del correo.

OpenPGP tampoco admite [secreto hacia adelante](https://es.wikipedia.org/wiki/Secreto_hacia_adelante), lo que significa que si tu clave privada o la del destinatario es robada alguna vez, todos los mensajes anteriores cifrados con ella quedarán expuestos: [¿Cómo protejo mis claves privadas?](cap-13.md) Considera usar un medio que proporcione secreto hacia adelante:

[Comunicación en tiempo real](cap-32.md){ .md-button }

</details>

## Multiplataforma

### Thunderbird

<div class="admonition recommendation" markdown>

![Logo de Thunderbird](assets/images/email-clients/thunderbird.svg){ align=right }

**Thunderbird** es un cliente de correo, grupos de noticias, feeds de noticias y chat (XMPP, IRC, Matrix) gratuito, de código abierto y multiplataforma desarrollado por la comunidad de Thunderbird, y anteriormente por la Fundación Mozilla.

[:octicons-home-16: Página principal](https://thunderbird.net){ .md-button .md-button--primary }
[:octicons-eye-16:](https://mozilla.org/privacy/thunderbird){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.mozilla.org/products/thunderbird){ .card-link title="Documentación" }
[:octicons-code-16:](https://hg.mozilla.org/comm-central){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=net.thunderbird.android)
- [:simple-github: GitHub](https://github.com/thunderbird/thunderbird-android/releases)
- [:fontawesome-brands-windows: Windows](https://thunderbird.net)
- [:simple-apple: macOS](https://thunderbird.net)
- [:simple-linux: Linux](https://thunderbird.net)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.mozilla.Thunderbird)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al responder a alguien en una lista de correo en Thunderbird Mobile, la opción «responder» también puede incluir la lista de correo. Para más información, consulta [thunderbird/thunderbird-android #3738](https://github.com/thunderbird/thunderbird-android/issues/3738).

</div>

#### Configuración recomendada

<div class="annotate" markdown>

Recomendamos cambiar algunas de estas opciones para hacer que Thunderbird Desktop sea un poco más privado.

Estas opciones se pueden encontrar en :material-menu: → **Configuración** → **Privacidad y seguridad**.

##### Contenido web

- [ ] Desmarca **Recordar sitios web y enlaces que he visitado**
- [ ] Desmarca **Aceptar cookies de los sitios** (1)

</div>

1. Puede que necesites mantener esta opción marcada cuando inicias sesión en algunos proveedores como Gmail, o a través del SSO de una institución. Deberías desmarcarla una vez que hayas iniciado sesión con éxito.

##### Telemetría

- [ ] Desmarca **Permitir que Thunderbird envíe datos técnicos y de interacción a Mozilla**

#### Thunderbird-user.js (avanzado)

[`thunderbird-user.js`](https://github.com/HorlogeSkynet/thunderbird-user.js) es un conjunto de opciones de configuración que tiene como objetivo desactivar tantas de las funciones de navegación web dentro de Thunderbird Desktop como sea posible para reducir la superficie de ataque y mantener la privacidad. Algunos de los cambios son portados desde el [proyecto Arkenfox](cap-27.md#arkenfox-avanzado).

## Específicos de plataforma

### Apple Mail (macOS)

<div class="admonition recommendation" markdown>

![Logo de Apple Mail](assets/images/email-clients/applemail.png){ align=right }

**Apple Mail** está incluido en macOS y se puede extender para tener soporte OpenPGP con [GPG Suite](cap-44.md#gpg-suite), que añade la capacidad de enviar correo cifrado con PGP.

[:octicons-home-16: Página principal](https://support.apple.com/guide/mail/welcome/mac){ .md-button .md-button--primary }
[:octicons-eye-16:](https://apple.com/legal/privacy/en-ww){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.apple.com/mail){ .card-link title="Documentación" }

</details>

</div>

<div class="admonition info" markdown>
<p class="admonition-title">Para quienes usan macOS Sonoma</p>

Actualmente, GPG Suite [aún no](https://gpgtools.com/sonoma) tiene una versión estable para macOS Sonoma.

</div>

Apple Mail tiene la capacidad de cargar contenido remoto en segundo plano o bloquearlo por completo y ocultar tu dirección IP a los remitentes en [macOS](https://support.apple.com/guide/mail/mlhl03be2866/mac) e [iOS](https://support.apple.com/guide/iphone/iphf084865c7/ios).

### FairEmail (Android)

<div class="admonition recommendation" markdown>

![Logo de FairEmail](assets/images/email-clients/fairemail.svg){ align=right }

**FairEmail** es una aplicación de correo mínima y de código abierto que usa estándares abiertos (IMAP, SMTP, OpenPGP) y minimiza el uso de datos y batería.

[:octicons-home-16: Página principal](https://email.faircode.eu){ .md-button .md-button--primary }
[:octicons-eye-16:](https://github.com/M66B/FairEmail/blob/master/PRIVACY.md){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/M66B/FairEmail/blob/master/FAQ.md){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/M66B/FairEmail){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://email.faircode.eu/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=eu.faircode.email)
- [:simple-github: GitHub](https://github.com/M66B/FairEmail/releases)

</details>

</div>

### GNOME Evolution (GNOME)

<div class="admonition recommendation" markdown>

![Logo de Evolution](assets/images/email-clients/evolution.svg){ align=right }

**Evolution** es una aplicación de gestión de información personal que proporciona funcionalidad integrada de correo, calendario y libreta de direcciones. Evolution tiene [documentación](https://gnome.pages.gitlab.gnome.org/evolution/help) extensa para ayudarte a empezar.

[:octicons-home-16: Página principal](https://gitlab.gnome.org/GNOME/evolution/-/wikis/home){ .md-button .md-button--primary }
[:octicons-eye-16:](https://gitlab.gnome.org/GNOME/evolution/-/wikis/Privacy-Policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://gnome.pages.gitlab.gnome.org/evolution/help){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.gnome.org/GNOME/evolution){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://gnome.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.gnome.Evolution)

</details>

</div>

### Kontact (KDE)

<div class="admonition recommendation" markdown>

![Logo de Kontact](assets/images/email-clients/kontact.svg){ align=right }

**Kontact** es una aplicación de gestión de información personal (PIM) del proyecto [KDE](https://kde.org). Proporciona un cliente de correo, libreta de direcciones, cliente RSS y un organizador.

[:octicons-home-16: Página principal](https://kontact.kde.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://kde.org/privacypolicy-apps){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://kontact.kde.org/users){ .card-link title="Documentación" }
[:octicons-code-16:](https://invent.kde.org/pim/kmail){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://kde.org/community/donations){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-linux: Linux](https://kontact.kde.org/download)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.kde.kontact)

</details>

</div>

### Mailvelope (Navegador)

<div class="admonition recommendation" markdown>

![Logo de Mailvelope](assets/images/email-clients/mailvelope.svg){ align=right }

**Mailvelope** es una extensión de navegador que permite el intercambio de correos cifrados siguiendo el estándar de cifrado OpenPGP.

[:octicons-home-16: Página principal](https://mailvelope.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://mailvelope.com/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://mailvelope.com/faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/mailvelope/mailvelope){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/mailvelope)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/mailvelope/kajibbejlbohfaggdiogboambcijhkke)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/mailvelope/dgcbddhdhjppfdfjpciagmmibadmoapc)

</details>

</div>

### NeoMutt (CLI)

<div class="admonition recommendation" markdown>

![Logo de NeoMutt](assets/images/email-clients/mutt.svg){ align=right }

**NeoMutt** es un lector de correo de código abierto para línea de comandos para Linux y BSD. Es un fork de [Mutt](https://es.wikipedia.org/wiki/Mutt_(cliente_de_correo)) con características añadidas.

NeoMutt es un cliente basado en texto que tiene una curva de aprendizaje pronunciada. Sin embargo, es muy personalizable.

[:octicons-home-16: Página principal](https://neomutt.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://neomutt.org/guide){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/neomutt/neomutt){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://paypal.com/paypalme/russon){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-apple: macOS](https://neomutt.org/distro)
- [:simple-linux: Linux](https://neomutt.org/distro)

</details>

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- Las aplicaciones desarrolladas para sistemas operativos de código abierto deben ser de código abierto.
- No deben recopilar telemetría, o tener una forma fácil de desactivar toda la telemetría.
- Deben admitir el cifrado de mensajes OpenPGP.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Debería ser de código abierto.
- Debería ser multiplataforma.
- No debería recopilar ninguna telemetría por defecto.
- Debería admitir OpenPGP de forma nativa, es decir, sin extensiones.
- Debería admitir almacenar correos cifrados con OpenPGP localmente.
