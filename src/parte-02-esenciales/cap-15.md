---
fuente: "upstream/privacyguides.org/docs/email-aliasing.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Alias de correo electrónico"
icon: material/email-lock
descripcion: Un servicio de alias de correo electrónico te permite generar fácilmente una nueva dirección de correo para cada sitio web en el que te registres.
---

<!--
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }
- [:material-account-search: Exposición pública](cap-03.md#limitar-la-informacion-publica){ .pg-green }

Un **servicio de alias de correo electrónico** te permite generar fácilmente una nueva dirección de correo para cada sitio web en el que te registres. Los alias de correo que generes se reenvían entonces a una dirección de correo de tu elección, ocultando tanto tu dirección de correo «principal» como la identidad de tu [proveedor de correo](cap-14.md).

El alias de correo también puede actuar como safeguard en caso de que tu proveedor de correo deje de operar algún día. En ese escenario, puedes reenrutar fácilmente tus alias a una nueva dirección de correo. Sin embargo, a cambio, estás depositando confianza en el servicio de alias para que siga funcionando.

## Beneficios

Usar un servicio que te permita gestionar individualmente los alias de correo tiene una serie de beneficios sobre los métodos convencionales de gestión de buzones/filtrado:

### Frente al «plus addressing»

El verdadero alias de correo es mejor que el «plus addressing» comúnmente usado y admitido por muchos proveedores, que te permite crear alias como `tunombre+[cualquiercosa]@ejemplo.com`, porque los sitios web, anunciantes y redes de rastreo pueden eliminar trivialmente cualquier cosa después del signo `+`. Organizaciones como el [IAB](https://es.wikipedia.org/wiki/Interactive_Advertising_Bureau) exigen que los anunciantes [normalicen las direcciones de correo electrónico](https://shkspr.mobi/blog/2023/01/the-iab-loves-tracking-users-but-it-hates-users-tracking-them) para que puedan correlacionarse y rastrearse, independientemente de los deseos de privacidad de los usuarios.

### Frente a los alias «catch-all»

Usar un servicio dedicado de alias de correo tiene una serie de beneficios sobre un alias «catch-all» en un dominio personalizado:

- Los alias se pueden activar y desactivar individualmente cuando los necesites, evitando que los sitios web te envíen correos aleatoriamente.
- Las respuestas se envían desde la dirección del alias, protegiendo tu dirección de correo real.

### Frente a los servicios de correo temporal

Los servicios de alias de correo también tienen una serie de beneficios sobre los servicios de «correo temporal»:

- Los alias son permanentes y se pueden volver a activar si necesitas recibir algo como un restablecimiento de contraseña.
- Los correos se envían a tu buzón de confianza en lugar de ser almacenados por el proveedor del alias.
- Los servicios de correo temporal típicamente tienen buzones públicos a los que cualquiera que conozca la dirección puede acceder, mientras que los alias son privados para ti.

## Proveedores recomendados

<div class="grid cards" markdown>

- ![Logo de Addy.io](assets/images/email-aliasing/addy.svg){ .twemoji } [Addy.io](#addyio)
- ![Logo de SimpleLogin](assets/images/email-aliasing/simplelogin.svg){ .twemoji } [SimpleLogin](#simplelogin)

</div>

Nuestras recomendaciones de alias de correo son proveedores que te permiten crear alias en dominios que ellos controlan, así como en tu(s) propio(s) dominio(s) personalizado(s) por una tarifa anual modesta. También se pueden autoalojar si quieres el máximo control. Sin embargo, usar un dominio personalizado puede tener inconvenientes relacionados con la privacidad: si eres la única persona que usa tu dominio personalizado, tus acciones pueden rastrearse fácilmente entre sitios web simplemente mirando el nombre de dominio en la dirección de correo e ignorando todo lo anterior al símbolo `@`.

Usar un servicio de alias requiere confiar tanto en tu proveedor de correo como en tu proveedor de alias con tus mensajes no cifrados. Algunos proveedores mitigan esto ligeramente con cifrado PGP automático[^1], lo que reduce el número de partes en las que necesitas confiar de dos a una cifrando los correos entrantes antes de que se entreguen a tu proveedor de buzón final.

### Addy.io

<div class="admonition recommendation" markdown>

![Logo de Addy.io](assets/images/email-aliasing/addy.svg){ align=right }

**Addy.io** te permite crear 10 alias de dominio en un dominio compartido de forma gratuita, o alias «estándar» [ilimitados](https://addy.io/faq/#what-is-a-standard-alias).

[:octicons-home-16: Página principal](https://addy.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://addy.io/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://addy.io/faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/anonaddy){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://addy.io/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://addy.io/faq/#is-there-an-android-app)
- [:simple-appstore: App Store](https://addy.io/faq/#is-there-an-ios-app)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/addy_io)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/iadbdpnoknmbdeolbapdackdcogdmjpe)

</details>

</div>

El número de alias compartidos (que terminan en un dominio compartido como `@addy.io`) que puedes crear depende del [plan](https://addy.io/#pricing) al que estés suscrito. Puedes pagar estos planes usando [criptomoneda](https://addy.io/help/subscribing-with-cryptocurrency) o comprar un código de vale en [ProxyStore](https://addy.io/help/voucher-codes), el revendedor oficial de Addy.io.

Puedes crear alias estándar ilimitados que terminen en un dominio como `@[nombredeusuario].addy.io` o un dominio personalizado en los planes de pago. Sin embargo, como se mencionó anteriormente, esto puede ser perjudicial para la privacidad porque la gente puede vincular trivialmente tus alias estándar entre sí basándose únicamente en el nombre de dominio. Son útiles donde un dominio compartido pueda ser bloqueado por un servicio.

Securitum [auditorizó](https://addy.io/blog/addy-io-passes-independent-security-audit) Addy.io en septiembre de 2023 y no se identificaron vulnerabilidades significativas.

Características gratuitas notables:

- [x] 10 alias compartidos
- [x] Alias estándar ilimitados
- [ ] Sin respuestas salientes
- [x] 1 buzón de destinatario
- [x] Cifrado PGP automático[^1]

Si cancelas tu suscripción, seguirás disfrutando de las características de tu plan de pago hasta que finalice el ciclo de facturación. Después del final de tu ciclo de facturación actual, la mayoría de las características de pago (incluidos los dominios personalizados) se [desactivarán](https://addy.io/faq/#what-happens-if-i-have-a-subscription-but-then-cancel-it), la configuración de la cuenta de pago se revertirá a sus valores predeterminados, y el «catch-all» se habilitará si estaba previamente desactivado.

### SimpleLogin

<div class="admonition recommendation" markdown>

![Logo de SimpleLogin](assets/images/email-aliasing/simplelogin.svg){ align=right }

**SimpleLogin** es un servicio gratuito que proporciona alias de correo en una variedad de nombres de dominio compartidos, y opcionalmente proporciona características de pago como alias ilimitados y dominios personalizados.

[:octicons-home-16: Página principal](https://simplelogin.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://simplelogin.io/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://simplelogin.io/docs){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/simple-login){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=io.simplelogin.android)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1494359858)
- [:simple-github: GitHub](https://github.com/simple-login/Simple-Login-Android/releases)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/simplelogin)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/dphilobhebphkdjbpfohgikllaljmgbn)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/diacfpipniklenphgljfkmhinphjlfff)
- [:simple-safari: Safari](https://apps.apple.com/app/id6475835429)

</details>

</div>

SimpleLogin fue [adquirido por Proton AG](https://proton.me/news/proton-and-simplelogin-join-forces) el 8 de abril de 2022, convirtiéndolo en una excelente opción para los usuarios de [Proton Mail](cap-14.md#proton-mail) como su buzón principal. Con esta adquisición, solo necesitas confiar en una única entidad para tus servicios de correo. SimpleLogin sigue permitiendo el reenvío a cualquier proveedor de correo de tu elección.

Puedes vincular tu cuenta de SimpleLogin en la configuración con tu cuenta de Proton. Si tienes Proton Pass Plus, Proton Unlimited o cualquier plan Proton multiusuario, tendrás SimpleLogin Premium de forma gratuita. Asimismo, tanto los [niveles gratuita y premium](https://simplelogin.io/pricing/) de SimpleLogin ahora incluyen suscripciones a Proton Pass. También puedes comprar un código de vale para SimpleLogin Premium de forma anónima a través de su revendedor oficial [ProxyStore](https://simplelogin.io/faq).

Securitum [auditorizó](https://simplelogin.io/blog/security-audit) SimpleLogin a principios de 2022 y todos los problemas [fueron resueltos](https://simplelogin.io/audit2022/web.pdf).

Características gratuitas notables:

- [x] 10 alias compartidos
- [x] Respuestas ilimitadas
- [x] 1 buzón de destinatario
- [ ] El cifrado PGP automático[^1] solo está disponible en planes de pago

Cuando tu suscripción finalice, todos los alias que hayas creado seguirán pudiendo recibir y enviar correos. Sin embargo, no podrás crear nuevos alias que excedan el límite del plan gratuito, ni podrás añadir un nuevo dominio, directorio o buzón.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proveedores que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), evaluamos a los proveedores de alias de correo con el mismo estándar que nuestros [criterios habituales de proveedores de correo](cap-14.md#criterios) cuando aplica. Te sugerimos que te familiarices con esta lista antes de elegir un servicio de alias de correo, y que realices tu propia investigación para asegurarte de que el proveedor que elijas es la elección correcta para ti.

[^1]: El cifrado PGP automático te permite cifrar los correos entrantes no cifrados antes de que se reenvíen a tu buzón, asegurando que tu proveedor de buzón principal nunca vea el contenido del correo sin cifrar.
