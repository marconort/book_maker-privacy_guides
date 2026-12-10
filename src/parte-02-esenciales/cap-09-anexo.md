---
fuente: "upstream/privacyguides.org/docs/multi-factor-authentication.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Autenticación multifactor"
icon: material/two-factor-authentication
descripcion: Estas herramientas te ayudan a asegurar tus cuentas de internet con autenticación multifactor sin enviar tus secretos a un tercero.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

<div class="admonition note" markdown>
<p class="admonition-title">Claves de hardware</p>

Las [recomendaciones de claves de seguridad hardware](cap-10.md) se han trasladado a su propia categoría.

</div>

Las **aplicaciones de autenticación multifactor** implementan un estándar de seguridad adoptado por el Internet Engineering Task Force (IETF) llamado **Contraseñas de un solo uso basadas en el tiempo**, o **TOTP**. Se trata de un método en el que los sitios web comparten un secreto contigo que utiliza tu aplicación autenticadora para generar un código de seis dígitos (normalmente) basado en la hora actual, que introduces al iniciar sesión en el sitio web para que lo compruebe. Normalmente, estos códigos se regeneran cada 30 segundos, y una vez que un nuevo código es generado, el antiguo se vuelve inútil. Incluso si un pirata informático consigue un código de seis dígitos, no hay forma de que puedan invertir ese código para obtener el secreto original o predecir de otro modo cuáles podrían ser los códigos futuros.

Recomendamos encarecidamente que uses aplicaciones TOTP móviles en lugar de alternativas de escritorio, ya que Android e iOS tienen mejor seguridad y aislamiento de aplicaciones que la mayoría de los sistemas operativos de escritorio.

## Ente Auth

<div class="admonition recommendation" markdown>

![Logo de Ente Auth](assets/images/multi-factor-authentication/ente-auth.svg){ align=right }

**Ente Auth** es una aplicación gratuita y de código abierto que almacena y genera tokens TOTP. Se puede usar con una cuenta en línea para hacer copias de seguridad y sincronizar tus tokens entre tus dispositivos (y acceder a ellos a través de una interfaz web) de forma segura y cifrada de extremo a extremo. También se puede usar sin conexión en un único dispositivo sin necesidad de cuenta.

[:octicons-home-16: Página principal](https://ente.com/auth){ .md-button .md-button--primary } [:octicons-eye-16:](https://ente.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://ente.com/help/auth){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ente/ente/tree/main/mobile/apps/auth#readme){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=io.ente.auth)
- [:simple-appstore: App Store](https://apps.apple.com/app/id6444121398)
- [:simple-github: GitHub](https://github.com/ente/ente/releases?q=auth)
- [:octicons-browser-16: Web](https://auth.ente.com)

</details>

</div>

El código fuente del lado del servidor y la infraestructura subyacente de Ente Auth (si se usa con una cuenta en línea) fueron sometidos a una auditoría por [Cure53](https://ente.com/blog/cern-audit) en octubre de 2025.

## Aegis Authenticator (Android)

<div class="admonition recommendation" markdown>

![Logo de Aegis](assets/images/multi-factor-authentication/aegis.png){ align=right }

**Aegis Authenticator** es una aplicación gratuita y de código abierto para Android para gestionar tus tokens de verificación en dos pasos para tus servicios en línea. Aegis Authenticator opera completamente sin conexión/localmente, pero incluye la opción de exportar tus tokens para hacer copias de seguridad, a diferencia de muchas alternativas.

[:octicons-home-16: Página principal](https://getaegis.app){ .md-button .md-button--primary }
[:octicons-eye-16:](https://getaegis.app/aegis/privacy.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/beemdevelopment/Aegis/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/beemdevelopment/Aegis){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://buymeacoffee.com/beemdevelopment){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.beemdevelopment.aegis)
- [:simple-github: GitHub](https://github.com/beemdevelopment/Aegis/releases)

</details>

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- El código fuente debe estar disponible públicamente.
- No debe requerir conectividad a internet.
- La sincronización en la nube debe ser opcional; la funcionalidad de sincronización, si está disponible, debe ser cifrada de extremo a extremo.
