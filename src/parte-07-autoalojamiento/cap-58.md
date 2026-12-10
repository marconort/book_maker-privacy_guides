---
fuente: "upstream/privacyguides.org/docs/self-hosting/email-servers.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Servidores de correo electrónico
meta_title: "Autoalojamiento de correo electrónico - Privacy Guides"
icon: material/email
description: Para nuestros lectores más técnicos, autoalojar tu propio correo electrónico puede proporcionar garantías de privacidad adicionales al tener el control máximo sobre tus datos.
cover: email.webp
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2020-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Los administradores de sistemas avanzados pueden considerar configurar su propio **servidor de correo electrónico**. Los servidores de correo requieren atención y mantenimiento continuos para mantener las cosas seguras y la entrega de correo fiable. Además de las soluciones «todo en uno» que se indican a continuación, hemos seleccionado algunos artículos que cubren un enfoque más manual:

- [Configurar un servidor de correo con OpenSMTPD, Dovecot y Rspamd](https://poolp.org/posts/2019-09-14/setting-up-a-mail-server-with-opensmtpd-dovecot-and-rspamd) (2019)
- [Cómo ejecutar tu propio servidor de correo](https://www.c0ffee.net/blog/mail-server-guide) (agosto de 2017)

## Stalwart

<div class="admonition recommendation" markdown>

![Stalwart logo](../assets/images/self-hosting/stalwart.svg){ align=right }

**Stalwart** es un servidor de correo más reciente escrito en Rust que admite JMAP además de los protocolos estándar IMAP, POP3 y SMTP. Tiene una amplia variedad de opciones de configuración, pero también valores predeterminados muy razonables en términos de seguridad y funciones, lo que lo hace fácil de usar de inmediato. Tiene administración basada en web con soporte para TOTP 2FA y te permite introducir tu clave pública PGP para cifrar **todos** los mensajes entrantes.

[:octicons-home-16: Página principal](https://stalw.art){ .md-button .md-button--primary }
[:octicons-info-16:](https://stalw.art/docs/install){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/stalwartlabs){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/stalwartlabs){ .card-link title="Contribuir" }

</div>

La [implementación de PGP](https://stalw.art/docs/encryption/overview) de Stalwart es única entre nuestras recomendaciones autoalojadas y te permite operar tu propio servidor de correo con almacenamiento de mensajes cifrado, lo que reduce el riesgo de acceso no autorizado a tus correos electrónicos. Si además configuras el Web Key Directory (WKD) en tu dominio, y si utilizas un cliente de correo que admita PGP y WKD para el correo saliente (como Thunderbird), esta es la forma más sencilla de obtener compatibilidad autoalojada con cifrado de extremo a extremo con todos los usuarios de [Proton Mail](cap-14.md#proton-mail).

Stalwart **no** tiene un webmail integrado, por lo que tendrás que usarlo con un [cliente de correo electrónico dedicado](cap-16.md) o encontrar un webmail de código abierto que autoalojar, como la aplicación Mail de Nextcloud.

Utilizamos Stalwart para nuestro correo electrónico interno en *Privacy Guides*.

## Mailcow

<div class="admonition recommendation" markdown>

![Mailcow logo](../assets/images/self-hosting/mailcow.svg){ align=right }

**Mailcow** es un servidor de correo avanzado, perfecto para quienes tienen experiencia con Linux. Lo tiene todo en un contenedor de Docker: un servidor de correo con soporte DKIM, monitorización de antivirus y spam, webmail y ActiveSync con SOGo, y administración basada en web con soporte para 2FA.

[:octicons-home-16: Página principal](https://mailcow.email){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.mailcow.email){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/mailcow/mailcow-dockerized){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://servercow.de/mailcow?lang=en#sal){ .card-link title="Contribuir" }

</div>

## Mail-in-a-Box

<div class="admonition recommendation" markdown>

![Mail-in-a-Box logo](../assets/images/self-hosting/mail-in-a-box.svg){ align=right }

**Mail-in-a-Box** es un script de configuración automatizada para desplegar un servidor de correo en Ubuntu. Su objetivo es facilitar a la gente la configuración de su propio servidor de correo.

[:octicons-home-16: Página principal](https://mailinabox.email){ .md-button .md-button--primary }
[:octicons-info-16:](https://mailinabox.email/guide.html){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/mail-in-a-box/mailinabox){ .card-link title="Código fuente" }

</div>
