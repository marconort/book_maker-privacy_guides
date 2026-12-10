---
fuente: "upstream/privacyguides.org/docs/passwords.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Los mejores gestores de contraseñas para proteger tu privacidad y seguridad"
titulo: "Gestores de contraseñas"
icon: material/form-textbox-password
descripcion: Los gestores de contraseñas te permiten almacenar y gestionar de forma segura contraseñas y otras credenciales.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2019-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }
- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

Los **gestores de contraseñas** te permiten almacenar y gestionar de forma segura contraseñas y otras credenciales mediante el uso de una contraseña maestra.

[Introducción a las contraseñas :material-arrow-right-drop-circle:](cap-07.md)

<div class="admonition info" markdown>
<p class="admonition-title">Información</p>

Los gestores de contraseñas incorporados en software como navegadores y sistemas operativos a veces no son tan buenos como el software dedicado de gestión de contraseñas. La ventaja de un gestor de contraseñas incorporado es una buena integración con el software, pero a menudo puede ser muy simple y carecer de funciones de privacidad y seguridad que las ofertas independientes tienen.

Por ejemplo, el gestor de contraseñas en Microsoft Edge no ofrece cifrado de extremo a extremo en absoluto. El gestor de contraseñas de Google tiene E2EE [opcional](https://support.google.com/accounts/answer/11350823), y el de [Apple](https://support.apple.com/HT202303) ofrece E2EE por defecto.

</div>

## Basados en la nube

Estos gestores de contraseñas sincronizan tus contraseñas a un servidor en la nube para facilitar su accesibilidad desde todos tus dispositivos y protegerlas contra la pérdida del dispositivo.

### Bitwarden

<div class="admonition recommendation" markdown>

![Logo de Bitwarden](assets/images/password-management/bitwarden.svg){ align=right }

**Bitwarden** es un gestor de contraseñas y claves de paso (passkeys) gratuito y de código abierto. Su objetivo es resolver los problemas de gestión de contraseñas para individuos, equipos y organizaciones empresariales. Bitwarden está entre las mejores y más seguras soluciones para almacenar todos tus inicios de sesión y contraseñas mientras los mantiene convenientemente sincronizados entre todos tus dispositivos.

[:octicons-home-16: Página principal](https://bitwarden.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://bitwarden.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://bitwarden.com/help){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/bitwarden){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.x8bit.bitwarden)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1137397744)
- [:simple-github: GitHub](https://github.com/bitwarden/android/releases)
- [:fontawesome-brands-windows: Windows](https://bitwarden.com/download)
- [:simple-apple: macOS](https://bitwarden.com/download)
- [:simple-linux: Linux](https://bitwarden.com/download)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/com.bitwarden.desktop)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/bitwarden-password-manager)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/nngceckbapebfimnlniiiahkandclblb)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/jbkfoedolllekgbhcbcoahefnbanhhlh)
- [:simple-safari: Safari](https://apps.apple.com/app/id1352778147)

</details>

</div>

Bitwarden usa [PBKDF2](https://bitwarden.com/help/kdf-algorithms/#pbkdf2) como su algoritmo de función de derivación de claves (KDF) por defecto. También ofrece [Argon2](https://bitwarden.com/help/kdf-algorithms/#argon2id), que es más seguro, como alternativa. Puedes cambiar el algoritmo KDF de tu cuenta en la bóveda web:

- [x] Selecciona **Configuración → Seguridad → Claves → Algoritmo KDF → Argon2id**

El código del lado del servidor de Bitwarden es [de código abierto](https://github.com/bitwarden/server), por lo que si no quieres usar la nube de Bitwarden, puedes alojar fácilmente tu propio servidor de sincronización de Bitwarden.

### Proton Pass

<div class="admonition recommendation" markdown>

![Logo de Proton Pass](assets/images/password-management/protonpass.svg){ align=right }

**Proton Pass** es un gestor de contraseñas de código abierto y cifrado de extremo a extremo desarrollado por Proton, el equipo detrás de [Proton Mail](cap-14.md#proton-mail). Almacena de forma segura tus credenciales de inicio de sesión, genera alias de correo electrónico únicos, y admite y almacena claves de paso (passkeys).

[:octicons-home-16: Página principal](https://proton.me/pass){ .md-button .md-button--primary }
[:octicons-eye-16:](https://proton.me/pass/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://proton.me/support/pass){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/protonpass){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=proton.android.pass)
- [:simple-appstore: App Store](https://apps.apple.com/app/id6443490629)
- [:fontawesome-brands-windows: Windows](https://proton.me/pass/download)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/proton-pass)
- [:simple-googlechrome: Chrome](https://chromewebstore.google.com/detail/ghmbeldphafepmbegfdlkpapadhbakde)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/gcllgfdnfnllodcaambdaknbipemelie)
- [:octicons-browser-16: Web](https://pass.proton.me)

</details>

</div>

Con la adquisición de SimpleLogin en abril de 2022, Proton ha ofrecido una función de «ocultar mi correo» que te permite crear 10 alias (plan gratuito) o alias ilimitados (planes de pago).

Las aplicaciones móviles y la extensión de navegador de Proton Pass fueron sometidas a una auditoría realizada por Cure53 durante mayo y junio de 2023. La empresa de análisis de seguridad concluyó:

> Las aplicaciones y componentes de Proton Pass dejan una impresión bastante positiva en términos de seguridad.

Todos los problemas fueron abordados y corregidos poco después del [informe](https://res.cloudinary.com/dbulfrlrz/images/v1707561557/wp-pme/Cure53-proton-pass-20230717/Cure53-proton-pass-20230717.pdf).

### 1Password

<div class="admonition recommendation" markdown>

![Logo de 1Password](assets/images/password-management/1password.svg){ align=right }

**1Password** es un gestor de contraseñas con un fuerte enfoque en la seguridad y la facilidad de uso que te permite almacenar contraseñas, claves de paso, tarjetas de crédito, licencias de software y cualquier otra información sensible en una bóveda digital segura. Tu bóveda está alojada en los servidores de 1Password por una [cuota mensual](https://1password.com/sign-up).

1Password es [auditado](https://support.1password.com/security-assessments) de forma regular y proporciona un soporte al cliente excepcional. 1Password es de código cerrado; sin embargo, la seguridad del producto está documentada exhaustivamente en su [documento técnico de seguridad](https://1passwordstatic.com/files/security/1password-white-paper.pdf).

[:octicons-home-16: Página principal](https://1password.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://1password.com/legal/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.1password.com){ .card-link title="Documentación" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.onepassword.android)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1511601750)
- [:fontawesome-brands-windows: Windows](https://1password.com/downloads/windows)
- [:simple-apple: macOS](https://1password.com/downloads/mac)
- [:simple-linux: Linux](https://1password.com/downloads/linux)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/1password-x-password-manager)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/aeblfdkhhhdcdjpifhhbdiojplfjncoa)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/dppgmdbiimibapkepcbdbmkaabgiofem)
- [:simple-safari: Safari](https://apps.apple.com/app/id1569813296)
- [:octicons-browser-16: Web](https://my.1password.com/signin)

</details>

</div>

Tradicionalmente, 1Password ha ofrecido la mejor experiencia de usuario de gestor de contraseñas para personas que usan macOS e iOS; sin embargo, ahora ha alcanzado paridad de funciones en todas las plataformas. Los clientes de 1Password cuentan con muchas características orientadas a familias y personas menos técnicas, como una interfaz intuitiva para facilitar el uso y la navegación, así como funcionalidad avanzada. Cabe destacar que casi todas las funciones de 1Password están disponibles dentro de sus clientes nativos móviles o de escritorio.

Tu bóveda de 1Password está asegurada tanto con tu contraseña maestra como con una clave de seguridad aleatoria de 34 caracteres para cifrar tus datos en sus servidores. Esta clave de seguridad añade una capa de protección a tus datos porque tus datos están asegurados con alta entropía independientemente de tu contraseña maestra. Muchas otras soluciones de gestores de contraseñas dependen entièrement de la fortaleza de tu contraseña maestra para asegurar tus datos.

### Psono

<div class="admonition recommendation" markdown>

![Logo de Psono](assets/images/password-management/psono.svg){ align=right }

**Psono** es un gestor de contraseñas gratuito y de código abierto de Alemania, con un enfoque en la gestión de contraseñas para equipos. Psono admite el uso compartido seguro de contraseñas, archivos, marcadores y correos electrónicos. Todos los secretos están protegidos por una contraseña maestra.

[:octicons-home-16: Página principal](https://psono.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://psono.com/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://doc.psono.com){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.com/psono){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.psono.psono)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1545581224)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/psono-pw-password-manager)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/eljmjmgjkbmpmfljlmklcfineebidmlo)
- [:simple-docker: Docker Hub](https://hub.docker.com/r/psono/psono-client)

</details>

</div>

Psono proporciona documentación extensa para su producto. El cliente web de Psono se puede autoalojar; alternativamente, puedes elegir la Edición Community completa o la Edición Enterprise con características adicionales.

En abril de 2024, Psono añadió [soporte para claves de paso (passkeys)](https://psono.com/blog/psono-introduces-passkeys) solo para la extensión de navegador.

### Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

#### Requisitos mínimos

- Debe utilizar E2EE robusta, basada en estándares/modernos.
- Debe tener prácticas de cifrado y seguridad exhaustivamente documentadas.
- Debe tener una auditoría publicada de una tercera parte reputada e independiente.
- Toda la telemetría no esencial debe ser opcional.
- No debe recopilar más información personal identificable (PII) de la necesaria para fines de facturación.

#### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- La telemetría debería ser de aceptación (opt-in, desactivada por defecto) o no recopilarse en absoluto.
- Debería ser de código abierto y razonablemente autoalojable.

## Almacenamiento local

Estas opciones te permiten gestionar una base de datos de contraseñas cifrada localmente.

### KeePassXC

<div class="admonition recommendation" markdown>

![Logo de KeePassXC](assets/images/password-management/keepassxc.svg){ align=right }

**KeePassXC** es un fork comunitario de KeePassX, un port nativo multiplataforma de KeePass Password Safe, con el objetivo de extenderlo y mejorarlo con nuevas características y correcciones de errores para proporcionar un gestor de contraseñas de código abierto, multiplataforma, moderno y con abundantes funciones.

[:octicons-home-16: Página principal](https://keepassxc.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://keepassxc.org/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://keepassxc.org/docs){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/keepassxreboot/keepassxc){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://keepassxc.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://keepassxc.org/download/#windows)
- [:simple-apple: macOS](https://keepassxc.org/download/#mac)
- [:simple-linux: Linux](https://keepassxc.org/download/#linux)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.keepassxc.KeePassXC)
- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/keepassxc-browser)
- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/oboonakemofpalcgghocfoadofidjkkk)

</details>

</div>

KeePassXC almacena sus datos de exportación como archivos [CSV](https://es.wikipedia.org/wiki/Valores_separados_por_comas). Puedes encontrar pérdida de datos si importas este archivo en otro gestor de contraseñas. Te aconsejamos que compruebes cada registro manualmente.

### KeePassDX (Android)

<div class="admonition recommendation" markdown>

![Logo de KeePassDX](assets/images/password-management/keepassdx.svg){ align=right }

**KeePassDX** es un gestor de contraseñas ligero para Android; permite editar datos cifrados en un único archivo en formato KeePass y puede rellenar formularios de forma segura.

[:octicons-home-16: Página principal](https://keepassdx.com){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/Kunzisoft/KeePassDX/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Kunzisoft/KeePassDX){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://keepassdx.com/#donation){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.kunzisoft.keepass.free)
- [:simple-github: GitHub](https://github.com/Kunzisoft/KeePassDX/releases)

</details>

</div>

La [versión pro](https://play.google.com/store/apps/details?id=com.kunzisoft.keepass.pro) de la aplicación te permite desbloquear contenido cosmético y características de protocolos no estándar, pero lo más importante es que ayuda y fomenta el desarrollo.

### KeePassium (iOS y macOS)

<div class="admonition recommendation" markdown>

![Logo de KeePassium](assets/images/password-management/keepassium.svg){ align=right }

KeePassium es un gestor de contraseñas comercial y de código abierto creado por KeePassium Labs que es compatible con otras aplicaciones KeePass. Proporciona soporte de autorrelleno, gestión de claves de paso (passkeys), sincronización automática bidireccional a través de [la mayoría de los proveedores de almacenamiento en la nube](https://support.keepassium.com/kb/sync), y más.

[:octicons-home-16: Página principal](https://keepassium.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://keepassium.com/privacy/app){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.keepassium.com){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/keepassium/KeePassium){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://keepassium.com/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-appstore: App Store](https://apps.apple.com/us/app/id1435127111)

</details>

</div>

KeePassium ofrece una [versión Premium](https://keepassium.com/pricing) con características adicionales como soporte para múltiples bases de datos, soporte para YubiKey y una herramienta de auditoría de contraseñas.

La aplicación iOS de KeePassium fue [auditada](https://cure53.de/pentest-report_keepassium.pdf) por Cure53 en octubre de 2024, y todos los [problemas](https://keepassium.com/blog/2024/11/independent-security-audit-complete) encontrados en la auditoría fueron posteriormente corregidos.

### Gopass (CLI)

<div class="admonition recommendation" markdown>

![Logo de Gopass](assets/images/password-management/gopass.svg){ align=right }

**Gopass** es un gestor de contraseñas mínimo para la línea de comandos escrito en Go. Se puede usar dentro de aplicaciones de scripting y funciona en todos los principales sistemas operativos de escritorio y servidor.

[:octicons-home-16: Página principal](https://gopass.pw){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/gopasspw/gopass/tree/master/docs){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/gopasspw/gopass){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/dominikschulz){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://gopass.pw/#install-windows)
- [:simple-apple: macOS](https://gopass.pw/#install-macos)
- [:simple-linux: Linux](https://gopass.pw/#install-linux)
- [:simple-freebsd: FreeBSD](https://gopass.pw/#install-bsd)

</details>

</div>

### Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- Debe ser multiplataforma.
