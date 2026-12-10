---
fuente: "upstream/privacyguides.org/docs/email.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Recomendaciones de correo electrónico privado y cifrado"
titulo: "Servicios de correo electrónico"
icon: material/email
descripcion: Estos proveedores de correo ofrecen un buen lugar para almacenar tus correos de forma segura, y muchos ofrecen cifrado OpenPGP interoperable con otros proveedores.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

El correo electrónico es prácticamente una necesidad para usar cualquier servicio en línea; sin embargo, no lo recomendamos para conversaciones persona a persona. En lugar de usar el correo electrónico para contactar con otras personas, considera usar un medio de mensajería instantánea que admita secreto hacia adelante.

[Mensajería instantánea recomendada](cap-32.md){ .md-button }

## Proveedores recomendados

Para todo lo demás, recomendamos una variedad de proveedores de correo electrónico basados en modelos de negocio sostenibles y en funciones de seguridad y privacidad integradas. Lee nuestra [lista completa de criterios](#criterios) para más información.

| Proveedor | OpenPGP / WKD | IMAP / SMTP | Almacenamiento cifrado | Métodos de pago anónimos |
|---|---|---|---|---|
| [Proton Mail](#proton-mail) | :material-check:{ .pg-green } | :material-information-outline:{ .pg-blue } Solo planes de pago | :material-check:{ .pg-green } | Efectivo <br>Monero vía tercero |
| [Mailbox Mail](#mailbox-mail) | :material-check:{ .pg-green } | :material-check:{ .pg-green } | :material-information-outline:{ .pg-blue } Solo correo | Efectivo |
| [Tuta](#tuta) | :material-alert-outline:{ .pg-orange } | :material-alert-outline:{ .pg-orange } | :material-check:{ .pg-green } | Monero vía tercero <br>Efectivo vía tercero |

Además de (o en lugar de) un proveedor de correo recomendado aquí, puede que desees considerar un [servicio dedicado de alias de correo](cap-15.md#proveedores-recomendados) para proteger tu privacidad. Entre otras cosas, estos servicios pueden ayudar a proteger tu bandeja de entrada real del spam, evitar que los anunciantes correlacionen tus cuentas y cifrar todos los mensajes entrantes con PGP.

- [Más información :material-arrow-right-drop-circle:](cap-15.md)

## Servicios compatibles con OpenPGP

Estos proveedores admiten de forma nativa el cifrado/descifrado OpenPGP y el estándar [Web Key Directory (WKD)](cap-13.md#que-es-el-estandar-web-key-directory), permitiendo correos cifrados de extremo a extremo agnósticos del proveedor. Por ejemplo, un usuario de Proton Mail podría enviar un mensaje E2EE a un usuario de Mailbox Mail, o podrías recibir notificaciones cifradas con OpenPGP de servicios de internet que lo admitan.

<div class="grid cards" markdown>

- ![Logo de Proton Mail](assets/images/email/protonmail.svg){ .twemoji } [Proton Mail](#proton-mail)
- ![Logo de Mailbox Mail](assets/images/email/mailbox-mail.svg){ .twemoji } [Mailbox Mail](#mailbox-mail)

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Al usar tecnología E2EE como OpenPGP, tu correo seguirá teniendo algunos metadatos que no están cifrados en la cabecera del correo, generalmente incluyendo la línea de asunto. Lee más sobre los [metadatos del correo](cap-13.md#vision-general-de-los-metadatos-del-correo-electronico).

OpenPGP tampoco admite secreto hacia adelante, lo que significa que si la clave privada tuya o del destinatario del mensaje es robada alguna vez, todos los mensajes anteriores cifrados con ella quedarán expuestos.

- [¿Cómo protejo mis claves privadas?](cap-13.md#como-protejo-mis-claves-privadas)

</div>

### Proton Mail

<div class="admonition recommendation" markdown>

![Logo de Proton Mail](assets/images/email/protonmail.svg){ align=right }

**Proton Mail** es un servicio de correo electrónico con un enfoque en la privacidad, el cifrado, la seguridad y la facilidad de uso. Han estado en operación desde 2013. Proton AG tiene su sede en Ginebra, Suiza.

El plan gratuito de Proton viene con 500 MB de almacenamiento de correo, que puedes aumentar hasta 1 GB de forma gratuita.

[:octicons-home-16: Página principal](https://proton.me/mail){ .md-button .md-button--primary }
[:simple-torbrowser:](https://protonmailrmez3lotccipshtkleegetolb73fuirgj7r4o4vfu7ozyd.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://proton.me/mail/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://proton.me/support/mail){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ProtonMail){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=ch.protonmail.android)
- [:simple-appstore: App Store](https://apps.apple.com/app/id979659905)
- [:simple-github: GitHub](https://github.com/ProtonMail/android-mail/releases)
- [:fontawesome-brands-windows: Windows](https://proton.me/mail/bridge#download)
- [:simple-apple: macOS](https://proton.me/mail/bridge#download)
- [:simple-linux: Linux](https://proton.me/mail/bridge#download)
- [:octicons-browser-16: Web](https://mail.proton.me)

</details>

</div>

Las cuentas gratuitas tienen algunas limitaciones, como no poder buscar en el cuerpo del texto y no tener acceso a [Proton Mail Bridge](https://proton.me/mail/bridge), que es necesario para usar un [cliente de correo de escritorio recomendado](cap-16.md) como Thunderbird. Las cuentas de pago incluyen características como Proton Mail Bridge, almacenamiento adicional y soporte para dominios personalizados. El plan Proton Unlimited o cualquier plan Proton multiusuario incluye acceso a [SimpleLogin](cap-15.md#simplelogin) Premium.

Se proporcionó una [carta de atestación](https://res.cloudinary.com/dbulfrlrz/images/v1714639878/wp-pme/letter-of-attestation-proton-mail-20211109_3138714c61/letter-of-attestation-proton-mail-20211109_3138714c61.pdf) para las aplicaciones de Proton Mail en noviembre de 2021 por [Securitum](https://research.securitum.com).

Proton Mail tiene informes de fallos internos que **no** se comparten con terceros y pueden desactivarse.

#### :material-check:{ .pg-green } Dominios y alias personalizados

Los suscriptores de pago de Proton Mail pueden usar su propio dominio con el servicio o una dirección [catch-all](https://proton.me/support/catch-all). Proton Mail también admite [subdireccionamiento](https://proton.me/support/creating-aliases), que es útil para personas que no quieren comprar un dominio.

#### :material-check:{ .pg-green } Métodos de pago privados

Proton Mail [acepta](https://proton.me/support/payment-options) **efectivo** por correo además de tarjetas de crédito/débito estándar, pagos con [Bitcoin](cap-43.md#otras-monedas-bitcoin-ethereum-etc) y PayPal. Además, puedes usar [**Monero**](cap-39.md#monero) para comprar vales para Proton Mail Plus o Proton Unlimited a través de su revendedor [oficial](https://discuss.privacyguides.net/t/add-monero-as-an-anonymous-payment-method-for-proton-services/31058/15) [ProxyStore](https://dys2p.com/en/2025-09-09-proton.html).

#### :material-check:{ .pg-green } Seguridad de la cuenta

Proton Mail admite TOTP [autenticación de dos factores](https://proton.me/support/two-factor-authentication-2fa) y [claves de seguridad hardware](https://proton.me/support/2fa-security-key) usando estándares FIDO2 o U2F. El uso de una clave de seguridad hardware requiere configurar primero la autenticación de dos factores TOTP.

#### :material-check:{ .pg-green } Seguridad de los datos

Proton Mail almacena tus [correos](https://proton.me/blog/zero-access-encryption) y [calendarios](https://proton.me/news/protoncalendar-security-model) con cifrado basado en PGP en reposo, donde solo tú tienes las claves de descifrado necesarias para acceder a ellos más tarde.

Cierta información almacenada en [Proton Contacts](https://proton.me/support/proton-contacts), como nombres para mostrar y direcciones de correo, **no** están aseguradas con tus propias claves de cifrado, por lo que Proton puede leerlas. Los campos de contacto que están protegidos con tus propias claves de cifrado, como los números de teléfono, se indican con un icono de candado.

#### :material-check:{ .pg-green } Cifrado del correo

Proton Mail tiene [cifrado OpenPGP integrado](https://proton.me/support/how-to-use-pgp) en su webmail. Los correos a otras cuentas de Proton Mail se cifran automáticamente, y el cifrado a direcciones que no son de Proton Mail con una clave OpenPGP se puede activar fácilmente en la configuración de tu cuenta. Proton también admite el descubrimiento automático de claves externas con WKD. Esto significa que los correos enviados a otros proveedores que usan WKD también se cifrarán automáticamente con OpenPGP, sin necesidad de intercambiar manualmente claves públicas PGP con tus contactos. También te permiten [cifrar mensajes a direcciones que no son de Proton Mail sin OpenPGP](https://proton.me/support/password-protected-emails), sin necesidad de que se registren en una cuenta de Proton Mail.

Proton Mail también publica las claves públicas de las cuentas Proton vía HTTP desde su WKD. Esto permite que las personas que no usan Proton Mail encuentren fácilmente las claves OpenPGP de las cuentas de Proton Mail para E2EE entre proveedores. Esto solo se aplica a direcciones de correo que terminan en uno de los dominios propios de Proton, como `@proton.me`. Si usas un dominio personalizado, debes [configurar WKD](cap-13.md#que-es-el-estandar-web-key-directory) por separado.

#### :material-information-outline:{ .pg-blue } Terminación de la cuenta

Si tienes una cuenta de pago y tu [factura no se paga](https://proton.me/support/delinquency) después de 14 días, no podrás acceder a tus datos. Después de 30 días, tu cuenta se volverá morosa y no recibirá correo entrante. Seguirás siendo facturado durante este período. Proton [eliminará las cuentas gratuitas inactivas](https://proton.me/support/inactive-accounts) después de un año. **No** puedes reutilizar la dirección de correo de una cuenta desactivada.

#### :material-information-outline:{ .pg-blue } Funcionalidad adicional

El plan [Unlimited](https://proton.me/support/proton-plans#proton-unlimited) de Proton Mail también permite el acceso a otros servicios de Proton además de proporcionar múltiples dominios personalizados, alias ilimitados de «ocultar mi correo» y 500 GB de almacenamiento.

### Mailbox Mail

<div class="admonition recommendation" markdown>

![Logo de Mailbox Mail](assets/images/email/mailbox-mail.svg){ align=right }

**Mailbox Mail** (anteriormente *Mailbox.org*) es un servicio de correo con un enfoque en ser seguro, sin anuncios y alimentado por energía 100% ecológica. Han estado en operación desde 2014. Mailbox Mail tiene su sede en Berlín, Alemania.

Las cuentas comienzan con hasta 2 GB de almacenamiento, que se puede ampliar según sea necesario.

[:octicons-home-16: Página principal](https://mailbox.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://mailbox.org/en/data-protection-privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://kb.mailbox.org/en/private){ .card-link title="Documentación" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:octicons-browser-16: Web](https://login.mailbox.org)

</details>

</div>

#### :material-check:{ .pg-green } Dominios y alias personalizados

Mailbox Mail te permite usar tu propio dominio, y admiten direcciones [catch-all](https://kb.mailbox.org/en/private/custom-domains/use-your-own-domain-with-catch-all/). Mailbox Mail también admite [subdireccionamiento](https://kb.mailbox.org/en/private/e-mail/what-is-an-alias-and-how-do-i-use-it/), que es útil si no quieres comprar un dominio.

#### :material-check:{ .pg-green } Métodos de pago privados

Mailbox Mail no acepta ninguna criptomoneda como resultado de que su procesador de pagos BitPay suspendiera operaciones en Alemania. Sin embargo, sí aceptan **efectivo** por correo, **pago en efectivo** a cuenta bancaria, transferencia bancaria, tarjeta de crédito, PayPal y un par de procesadores específicos alemanes: Paydirekt y Sofortüberweisung.

#### :material-check:{ .pg-green } Seguridad de la cuenta

Mailbox Mail admite [autenticación de dos factores](https://kb.mailbox.org/en/private/security-and-privacy/how-to-use-two-factor-authentication-2fa/) solo para su webmail. Puedes usar TOTP o una [YubiKey](cap-10.md#yubikey) vía [YubiCloud](https://yubico.com/products/services-software/yubicloud). Los estándares web como [WebAuthn](cap-09.md#fido-fast-identity-online) aún no son compatibles.

#### :material-information-outline:{ .pg-blue } Seguridad de los datos

Mailbox Mail permite el cifrado del correo entrante usando su [buzón cifrado](https://kb.mailbox.org/en/private/encryption/your-encrypted-mailbox/). Los nuevos mensajes que recibas se cifrarán entonces inmediatamente con tu clave pública.

Sin embargo, [Open-Xchange](https://es.wikipedia.org/wiki/Open-Xchange), la plataforma de software usada por Mailbox Mail, [no admite](https://kb.mailbox.org/en/business/security-privacy-article/encryption-of-calendar-and-address-book/) el cifrado de tu libreta de direcciones y calendario. Una [opción independiente](cap-46.md) puede ser más apropiada para esos datos.

#### :material-check:{ .pg-green } Cifrado del correo

Mailbox Mail tiene [cifrado integrado](https://kb.mailbox.org/en/private/encryption/how-can-e-mails-be-encrypted-with-pgp/) en su webmail, que simplifica el envío de mensajes a personas con claves públicas OpenPGP. También permiten que [destinatarios remotos descifren un correo](https://kb.mailbox.org/en/private/encryption/my-recipient-does-not-use-pgp/) en los servidores de Mailbox Mail. Esta función es útil cuando el destinatario remoto no tiene OpenPGP y no puede descifrar una copia del correo en su propio buzón.

Mailbox Mail también admite el descubrimiento de claves públicas vía HTTP desde su WKD. Esto permite que personas fuera de Mailbox Mail encuentren fácilmente las claves OpenPGP de las cuentas de Mailbox Mail para E2EE entre proveedores. Esto solo se aplica a direcciones de correo que terminan en uno de los dominios propios de Mailbox Mail, como `@mailbox.org`. Si usas un dominio personalizado, debes [configurar WKD](cap-13.md#que-es-el-estandar-web-key-directory) por separado.

#### :material-information-outline:{ .pg-blue } Terminación de la cuenta

Tu cuenta se establecerá como una cuenta de usuario restringida cuando finalice tu contrato. Se eliminará irrevocablemente después de [30 días](https://kb.mailbox.org/en/private/account/reactivate-a-deleted-account).

#### :material-information-outline:{ .pg-blue } Funcionalidad adicional

Puedes acceder a tu cuenta de Mailbox Mail vía IMAP/SMTP usando su [servicio .onion](https://kb.mailbox.org/en/en/private/security-privacy/using-the-tor-exit-node-from-mailbox/). Sin embargo, la interfaz de webmail no se puede acceder a través de su servicio .onion, y puede que experimentes errores de certificado TLS.

Todas las cuentas vienen con almacenamiento en la nube limitado que [se puede cifrar](https://kb.mailbox.org/en/private/drive/encrypt-files-on-your-drive/). Mailbox Mail también ofrece el alias [@secure.mailbox.org](https://kb.mailbox.org/en/business/e-mail-article/ensuring-e-mails-are-sent-securely/), que impone el cifrado TLS en la conexión entre servidores de correo, de lo contrario el mensaje no se enviará en absoluto. Mailbox Mail también admite [Exchange ActiveSync](https://es.wikipedia.org/wiki/Exchange_ActiveSync) además de los protocolos de acceso estándar como IMAP y POP3.

Mailbox Mail tiene una función de legado digital para todos los planes. Puedes elegir si deseas que cualquiera de tus datos se transmita a herederos, siempre que soliciten y proporcionen tu testamento. Alternativamente, puedes nominar a una persona por nombre y dirección.

## Más proveedores

Estos proveedores cifran tus correos de forma que solo tú puedas leerlos más tarde, lo que los convierte en grandes opciones para mantener tus correos almacenados seguros. Sin embargo, no admiten estándares de cifrado interoperables para comunicaciones E2EE entre diferentes proveedores.

### Tuta

<div class="admonition recommendation" markdown>

![Logo de Tuta](assets/images/email/tuta.svg#only-light){ align=right }
![Logo de Tuta](assets/images/email/tuta-dark.svg#only-dark){ align=right }

**Tuta** (anteriormente *Tutanota*) es un servicio de correo con un enfoque en la seguridad y la privacidad mediante el uso del cifrado. Tuta ha estado en operación desde 2011 y tiene su sede en Hannover, Alemania.

Las cuentas gratuitas comienzan con 1 GB de almacenamiento.

[:octicons-home-16: Página principal](https://tuta.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://tuta.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://tuta.com/support){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/tutao/tutanota){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://tuta.com/community){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=de.tutao.tutanota)
- [:simple-appstore: App Store](https://apps.apple.com/app/id922429609)
- [:simple-github: GitHub](https://github.com/tutao/tutanota/releases)
- [:fontawesome-brands-windows: Windows](https://tuta.com/#download)
- [:simple-apple: macOS](https://tuta.com/#download)
- [:simple-linux: Linux](https://tuta.com/#download)
- [:octicons-browser-16: Web](https://app.tuta.com)

</details>

</div>

Tuta no admite el [protocolo IMAP](https://tuta.com/support#imap) ni el uso de [clientes de correo de terceros](cap-16.md), y tampoco podrás añadir [cuentas de correo externas](https://github.com/tutao/tutanota/issues/544#issuecomment-670473647) a la aplicación de Tuta. La [importación de correos](https://github.com/tutao/tutanota/issues/630) tampoco está admitida actualmente, aunque esto [está previsto que cambie](https://tuta.com/blog/kickoff-import). Los correos se pueden exportar [individualmente o por selección masiva](https://tuta.com/support#generalMail) por carpeta, lo que puede ser inconveniente si tienes muchas carpetas.

#### :material-check:{ .pg-green } Dominios y alias personalizados

Las cuentas de pago de Tuta pueden usar 15 o 30 alias dependiendo de su plan y alias ilimitados en [dominios personalizados](https://tuta.com/support#custom-domain). Tuta no permite el [subdireccionamiento (direcciones plus)](https://tuta.com/support#plus), pero puedes usar un [catch-all](https://tuta.com/support#settings-global) con un dominio personalizado.

#### :material-information-outline:{ .pg-blue } Métodos de pago privados

Tuta solo acepta directamente tarjetas de crédito y PayPal; sin embargo, puedes usar [**criptomoneda**](cap-39.md) para comprar tarjetas de regalo a través de su [asociación](https://tuta.com/support/#cryptocurrency) con ProxyStore.

#### :material-check:{ .pg-green } Seguridad de la cuenta

Tuta admite [autenticación de dos factores](https://tuta.com/support#2fa) con TOTP o U2F.

#### :material-check:{ .pg-green } Seguridad de los datos

Tuta almacena tus [correos](https://tuta.com/support#what-encrypted), [contactos de la libreta de direcciones](https://tuta.com/support#encrypted-address-book) y [calendarios](https://tuta.com/support#calendar) con cifrado fuerte donde solo tú tienes las claves de descifrado. Esto significa que los mensajes y otros datos almacenados en tu cuenta no pueden ser leídos por nadie más que tú después de que se almacenen.

#### :material-information-outline:{ .pg-blue } Cifrado del correo

Tuta [no usa OpenPGP](https://tuta.com/support/#pgp). Las cuentas de Tuta solo pueden recibir correos cifrados de cuentas de correo que no son de Tuta cuando se envían a través de un [buzón temporal de Tuta](https://tuta.com/support/#encrypted-email-external).

#### :material-information-outline:{ .pg-blue } Terminación de la cuenta

Tuta [eliminará las cuentas gratuitas inactivas](https://tuta.com/support#inactive-accounts) después de seis meses. Puedes reutilizar una cuenta gratuita desactivada si pagas.

#### :material-information-outline:{ .pg-blue } Funcionalidad adicional

Tuta ofrece la versión empresarial de [Tuta a organizaciones sin ánimo de lucro](https://tuta.com/blog/secure-email-for-non-profit) de forma gratuita o con un descuento considerable.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proveedores que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para cualquier proveedor de correo que desee ser recomendado, incluyendo la implementación de las mejores prácticas de la industria, tecnología moderna y más. Te sugerimos que te familiarices con esta lista antes de elegir un proveedor de correo, y que realices tu propia investigación para asegurarte de que el proveedor que elijas es la elección correcta para ti.

### Tecnología

Consideramos estas características importantes para proporcionar un servicio seguro y óptimo. Deberías considerar si el proveedor tiene las características que requieres.

**Mínimo para calificar:**

- Debe cifrar los datos de la cuenta de correo en reposo con cifrado asimétrico, donde solo el usuario tiene las claves privadas necesarias para descifrarlos.
- Debe ser capaz de exportar correos como [Mbox](https://es.wikipedia.org/wiki/Mbox) o .EML individuales con el estándar [RFC5322](https://datatracker.ietf.org/doc/rfc5322).
- Debe operar en infraestructura propia, es decir, no construido sobre proveedores de servicios de correo de terceros.

**Caso óptimo:**

- Debería cifrar todos los datos de la cuenta (contactos, calendarios, etc.) en reposo con cifrado asimétrico, donde solo el usuario tiene las claves privadas necesarias para descifrarlos.
- Debería proporcionar cifrado E2EE/PGP integrado en el webmail como comodidad.
- Debería admitir WKD para permitir un mejor descubrimiento de claves públicas OpenPGP vía HTTP. Los usuarios de GnuPG pueden obtener una clave con este comando: `gpg --locate-key usuario_ejemplo@ejemplo.com`.
- Soporte para un buzón temporal para usuarios externos. Esto es útil cuando quieres enviar un correo cifrado sin enviar una copia real a tu destinatario. Estos correos suelen tener una vida útil limitada y luego se eliminan automáticamente. Tampoco requieren que el destinatario configure ninguna criptografía como OpenPGP.
- Debería admitir [subdireccionamiento](https://es.wikipedia.org/wiki/Direcci%C3%B3n_de_correo_electr%C3%B3nico#Subdireccionamiento).
- Debería permitir a los usuarios usar su propio [nombre de dominio](https://es.wikipedia.org/wiki/Nombre_de_dominio). Los nombres de dominio personalizados son importantes para los usuarios porque les permiten mantener su agencia respecto al servicio, en caso de que empeore o sea adquirido por otra empresa que no priorice la privacidad.
- Funcionalidad de catch-all o alias para quienes usan sus propios dominios.
- Debería usar protocolos de acceso de correo estándar como IMAP, SMTP o [JMAP](https://es.wikipedia.org/wiki/JSON_Meta_Application_Protocol). Los protocolos de acceso estándar aseguran que los clientes puedan descargar fácilmente todo su correo, si desean cambiar a otro proveedor.
- Los servicios del proveedor de correo deberían estar disponibles vía un [servicio onion](https://es.wikipedia.org/wiki/.onion).

### Privacidad

Preferimos que nuestros proveedores recomendados recopilen la menor cantidad de datos posible.

**Mínimo para calificar:**

- Debe proteger la dirección IP del remitente, lo que puede implicar filtrarla para que no aparezca en el campo de cabecera `Received`.
- No debe requerir información personal identificable (PII) además de un nombre de usuario y una contraseña.
- La política de privacidad debe cumplir los requisitos definidos por el RGPD.

**Caso óptimo:**

- Debería aceptar [opciones de pago anónimas](cap-43.md) ([criptomoneda](cap-39.md), efectivo, tarjetas de regalo, etc.)
- Debería estar alojado en una jurisdicción con leyes sólidas de protección de la privacidad del correo.

### Seguridad

Los servidores de correo manejan muchos datos muy sensibles. Esperamos que los proveedores adopten las mejores prácticas de la industria para proteger a sus clientes.

**Mínimo para calificar:**

- Protección del webmail con 2FA, como [TOTP](cap-09.md#contrasena-de-un-solo-uso-basada-en-el-tiempo-totp).
- Cifrado en reposo, usando cifrado asimétrico donde el proveedor de servicios no tiene las claves de descifrado de los datos que almacena. Esto evita que un empleado deshonesto filtre datos a los que tiene acceso, o que un adversario remoto libere datos que ha robado obteniendo acceso no autorizado al servidor.
- Soporte para [DNSSEC](https://es.wikipedia.org/wiki/Extensiones_de_seguridad_para_el_Sistema_de_Nombres_de_Dominio).
- Sin errores ni vulnerabilidades TLS al ser perfilados por herramientas como [Hardenize](https://hardenize.com), [testssl.sh](https://testssl.sh) o [Qualys SSL Labs](https://ssllabs.com/ssltest); esto incluye errores relacionados con certificados y parámetros DH débiles, como los que llevaron a [Logjam](https://es.wikipedia.org/wiki/Logjam_(seguridad_inform%C3%A1tica)).
- Una preferencia de suite de servidor (opcional en TLS 1.3) para suites de cifrado fuertes que admitan secreto hacia adelante y cifrado autenticado.
- Una política válida de [MTA-STS](https://tools.ietf.org/html/rfc8461) y [TLS-RPT](https://tools.ietf.org/html/rfc8460).
- Registros [DANE](https://es.wikipedia.org/wiki/DANE) válidos.
- Registros [SPF](https://es.wikipedia.org/wiki/Sender_Policy_Framework) y [DKIM](https://es.wikipedia.org/wiki/DomainKeys_Identified_Mail) válidos.
- Debe tener un registro y política [DMARC](https://es.wikipedia.org/wiki/DMARC) adecuados o usar [ARC](https://es.wikipedia.org/wiki/Authenticated_Received_Chain) para autenticación. Si se usa autenticación DMARC, la política debe establecerse en `reject` o `quarantine`.
- Una preferencia de suite de servidor de TLS 1.2 o posterior y un plan para [RFC8996](https://datatracker.ietf.org/doc/rfc8996).
- Envío [SMTPS](https://es.wikipedia.org/wiki/SMTPS), asumiendo que usa SMTP.
- Estándares de seguridad web tales como:
    - [HTTP Strict Transport Security](https://es.wikipedia.org/wiki/HTTP_Strict_Transport_Security)
    - [Subresource Integrity](https://es.wikipedia.org/wiki/Subresource_Integrity) si se cargan cosas desde dominios externos.
- Debe admitir la visualización de [cabeceras de mensaje](https://es.wikipedia.org/wiki/Correo_electr%C3%B3nico#Cabecera_del_mensaje), ya que es una característica forense crucial para determinar si un correo es un intento de phishing.

**Caso óptimo:**

- Debería admitir autenticación hardware, es decir, U2F y [WebAuthn](cap-09.md#fido-fast-identity-online).
- [Registro de recurso CAA de DNS](https://tools.ietf.org/html/rfc6844) además del soporte DANE.
- Debería implementar [Authenticated Received Chain (ARC)](https://es.wikipedia.org/wiki/Authenticated_Received_Chain), que es útil para personas que publican en listas de correo [RFC8617](https://tools.ietf.org/html/rfc8617).
- Auditorías de seguridad publicadas de una firma第三 parte reputada.
- Programas de recompensa por errores (bug-bounty) y/o un proceso coordinado de divulgación de vulnerabilidades.
- Estándares de seguridad web tales como:
    - [Content Security Policy (CSP)](https://es.wikipedia.org/wiki/Content_Security_Policy)
    - [RFC9163 Expect-CT](https://datatracker.ietf.org/doc/rfc9163)

### Confianza

No confiarías tus finanzas a alguien con una identidad falsa, así que ¿por qué confiarles tu correo? Exigimos que nuestros proveedores recomendados sean públicos sobre su propiedad o liderazgo. También nos gustaría ver informes de transparencia frecuentes, especialmente en lo que respecta a cómo se gestionan las solicitudes gubernamentales.

**Mínimo para calificar:**

- Liderazgo o propiedad público.

**Caso óptimo:**

- Informes de transparencia frecuentes.

### Marketing

Con los proveedores de correo que recomendamos, nos gusta ver un marketing responsable.

**Mínimo para calificar:**

- Debe autoalojar analíticas (sin Google Analytics, Adobe Analytics, etc.).
- No debe tener ningún marketing irresponsable, que puede incluir lo siguiente:
    - Afirmaciones de «cifrado irrompible». El cifrado debe usarse con la intención de que puede no ser secreto en el futuro cuando exista la tecnología para romperlo.
    - Garantías de proteger el anonimato al 100%. Cuando alguien afirma que algo es 100%, significa que no hay certeza de fallo. Sabemos que la gente puede desanonimizarse bastante fácilmente de varias maneras, por ejemplo:
        - Reutilizar información personal, por ejemplo, (cuentas de correo, seudónimos únicos, etc.) a las que accedieron sin software de anonimato como Tor
        - [Huella digital del navegador](https://es.wikipedia.org/wiki/Huella_digital#Huella_digital_del_navegador)

**Caso óptimo:**

- Documentación clara y fácil de leer para tareas como configurar 2FA, clientes de correo, OpenPGP, etc.

### Funcionalidad adicional

Aunque no son requisitos estrictos, hay algunos otros factores de conveniencia o privacidad que tuvimos en cuenta al determinar qué proveedores recomendar.
