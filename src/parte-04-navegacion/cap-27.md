---
fuente: "upstream/privacyguides.org/docs/desktop-browsers.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Navegadores web respetuosos con la privacidad para PC y Mac"
titulo: "Navegadores de escritorio"
icon: material/laptop
descripcion: Estos navegadores que protegen la privacidad son los que actualmente recomendamos para la navegación estándar/no anónima en sistemas de escritorio.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Estos son nuestros **navegadores web de escritorio** y configuraciones recomendados actualmente para la navegación estándar/no anónima. Recomendamos [Mullvad Browser](#mullvad-browser) si te centras en protecciones fuertes de privacidad y anti-huella digital de fábrica, [Firefox](#firefox) para usuarios casuales de internet que buscan una buena alternativa a Google Chrome, y [Brave](#brave) si necesitas compatibilidad con el navegador Chromium.

Si necesitas navegar por internet de forma anónima, deberías usar el [Navegador Tor](cap-26.md) en su lugar. Hacemos algunas recomendaciones de configuración en esta página, pero el Navegador Tor ofrece las mejores protecciones contra el rastreo en línea.

## Mullvad Browser

<div class="admonition recommendation" markdown>

![Logo de Mullvad Browser](assets/images/browsers/mullvad_browser.svg){ align=right }

**Mullvad Browser** es una versión del [Navegador Tor](cap-26.md#navegador-tor) con las integraciones de la red Tor eliminadas. Su objetivo es proporcionar a los usuarios de VPN las tecnologías de navegador anti-huella digital del Navegador Tor, que son protecciones clave contra la [:material-eye-outline: Vigilancia masiva](cap-03.md#programas-de-vigilancia-masiva){ .pg-blue }. Está desarrollado por el Proyecto Tor y distribuido por [Mullvad](cap-17-anexo.md#mullvad), y **no** requiere el uso de la VPN de Mullvad.

[:octicons-home-16: Página principal](https://mullvad.net/en/browser){ .md-button .md-button--primary }
[:octicons-eye-16:](https://mullvad.net/en/help/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://mullvad.net/en/help/tag/mullvad-browser){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.torproject.org/tpo/applications/mullvad-browser){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://mullvad.net/en/download/browser/windows)
- [:simple-apple: macOS](https://mullvad.net/en/download/browser/macos)
- [:simple-linux: Linux](https://mullvad.net/en/download/browser/linux)

</details>

</div>

Al igual que el [Navegador Tor](cap-26.md), Mullvad Browser está diseñado para evitar la huella digital haciendo que la huella digital de tu navegador sea similar a la de un gran número de otros usuarios de Mullvad Browser, e incluye ajustes predeterminados y extensiones que se configuran automáticamente mediante los niveles de seguridad predeterminados: *Estándar*, *Más seguro* y *El más seguro*.

Por tanto, es imperativo que no modifiques el navegador en absoluto fuera de ajustar los [niveles de seguridad](https://tb-manual.torproject.org/security-settings) predeterminados. Al ajustar el nivel de seguridad, **debes** reiniciar siempre el navegador antes de continuar usándolo. De lo contrario, [los ajustes de seguridad pueden no aplicarse completamente](https://www.privacyguides.org/articles/2025/05/02/tor-security-slider-flaw), poniéndote en mayor riesgo de huella digital y exploits de lo que podrías esperar según el ajuste elegido.

Las modificaciones distintas de ajustar este ajuste harían tu huella digital única, derrotando el propósito de usar este navegador. Si quieres configurar tu navegador más a fondo y la huella digital no es una preocupación para ti, recomendamos [Firefox](#firefox) en su lugar.

### Anti-huella digital

**Sin** usar una [VPN](cap-17-anexo.md), Mullvad Browser proporciona protecciones contra [scripts de huella digital ingenuos](https://github.com/arkenfox/user.js/wiki/3.3-Overrides-%5BTo-RFP-or-Not%5D#-fingerprinting) similares a otros navegadores privados como Firefox+[Arkenfox](#arkenfox-avanzado) o [Brave](#brave). Mullvad Browser proporciona estas protecciones de fábrica, a costa de cierta flexibilidad y comodidad que otros navegadores privados pueden proporcionar.

==Para la protección anti-huella digital más fuerte, recomendamos usar Mullvad Browser junto **con** una VPN==, ya sea Mullvad u otro proveedor de VPN recomendado. Al usar una VPN con Mullvad Browser, compartirás una huella digital y un grupo de direcciones IP con muchos otros usuarios, dándote una «multitud» con la que mezclarte. Esta estrategia es la mejor forma de defenderse contra scripts de rastreo avanzados, y es la misma técnica anti-huella digital usada por el Navegador Tor.

Ten en cuenta que aunque puedes usar Mullvad Browser con cualquier proveedor de VPN, otras personas en esa VPN también deben estar usando Mullvad Browser para que esta «multitud» exista, algo que es más probable en Mullvad VPN comparado con otros proveedores. Mullvad Browser no tiene conectividad VPN incorporada, ni comprueba si estás usando una VPN antes de navegar; tu conexión VPN tiene que ser configurada y gestionada por separado.

Mullvad Browser viene con las extensiones de navegador *uBlock Origin* y *NoScript* preinstaladas. Aunque típicamente desaconsejamos añadir [extensiones de navegador](cap-29.md) *adicionales*, estas extensiones que vienen preinstaladas con el navegador **no** deberían eliminarse ni configurarse fuera de sus valores predeterminados, porque hacerlo haría notablemente que la huella digital de tu navegador fuera distinta de la de otros usuarios de Mullvad Browser. También viene preinstalada con la Extensión de Navegador Mullvad, que *puede* eliminarse de forma segura sin [impactar](https://mullvad.net/en/help/tag/mullvad-browser#112) en la huella digital de tu navegador si lo deseas, pero también es seguro mantenerla incluso si no usas Mullvad VPN.

### Modo de navegación privada

Mullvad Browser opera en modo de navegación privada permanente, lo que significa que tu historial, cookies y otros datos de sitios siempre se borrarán cada vez que se cierre el navegador. Tus marcadores, ajustes del navegador y ajustes de extensiones seguirán conservándose.

Esto es necesario para prevenir formas avanzadas de rastreo, pero tiene un coste en comodidad y algunas funciones de Firefox, como los Contenedores Multi-Cuenta. Recuerda que siempre puedes usar múltiples navegadores; por ejemplo, podrías considerar usar Firefox+Arkenfox para unos pocos sitios en los que quieras permanecer conectado o que de otro modo no funcionen adecuadamente en Mullvad Browser, y Mullvad Browser para la navegación general.

## Firefox

<div class="admonition recommendation" markdown>

![Logo de Firefox](assets/images/browsers/firefox.svg){ align=right }

**Firefox** proporciona ajustes de privacidad robustos como la [Protección mejorada contra el rastreo](https://support.mozilla.org/kb/enhanced-tracking-protection-firefox-desktop), que puede ayudar a bloquear varios [tipos de rastreo](https://support.mozilla.org/kb/enhanced-tracking-protection-firefox-desktop#w_what-enhanced-tracking-protection-blocks).

[:octicons-home-16: Página principal](https://firefox.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://mozilla.org/privacy/firefox){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.mozilla.org/products/firefox){ .card-link title="Documentación" }
[:octicons-code-16:](https://hg.mozilla.org/mozilla-central){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://donate.mozilla.org){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://mozilla.org/firefox/windows)
- [:simple-apple: macOS](https://mozilla.org/firefox/mac)
- [:simple-linux: Linux](https://mozilla.org/firefox/linux)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.mozilla.firefox)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Firefox incluye un [token de descarga](https://bugzilla.mozilla.org/show_bug.cgi?id=1677497#c0) único en las descargas desde el sitio web de Mozilla y usa telemetría en Firefox para enviar el token. El token **no** está incluido en las versiones del [FTP de Mozilla](https://ftp.mozilla.org/pub/firefox/releases/).

</div>

### Configuración recomendada de Firefox

Estas opciones se pueden encontrar en :material-menu: → **Ajustes**.

#### Búsqueda

- [ ] Desmarca **Mostrar sugerencias de búsqueda**

Las funciones de sugerencias de búsqueda pueden no estar disponibles en tu región.

Las sugerencias de búsqueda envían todo lo que escribes en la barra de direcciones al motor de búsqueda predeterminado, independientemente de si envías una búsqueda real. Desactivar las sugerencias de búsqueda te permite controlar con más precisión qué datos envías a tu proveedor de motor de búsqueda.

##### Firefox Suggest

[Firefox Suggest](https://support.mozilla.org/kb/firefox-suggest) es una función similar a las sugerencias de búsqueda. Recomendamos desactivarla por la misma razón por la que recomendamos desactivar las sugerencias de búsqueda. Si no ves estas opciones bajo el encabezado **Barra de direcciones**, no tienes la nueva experiencia y puedes ignorar estos cambios.

- [ ] Desmarca **Sugerencias de Firefox**
- [ ] Desmarca **Sugerencias de patrocinadores**

> Según Mozilla, ["Ciertas partes de Firefox Suggest están actualmente disponibles solo en algunas regiones."](https://support.mozilla.org/kb/firefox-suggest)

#### Privacidad y seguridad

##### Protección mejorada contra el rastreo

- [x] Selecciona la protección mejorada contra el rastreo **Estricta**

Esto te protege bloqueando rastreadores de redes sociales, scripts de huella digital (ten en cuenta que esto no te protege de *toda* la huella digital), criptomineros, cookies de rastreo entre sitios, y otros contenidos de rastreo. La Protección mejorada contra el rastreo (ETP) protege contra muchas amenazas comunes, pero no bloquea todas las vías de rastreo porque está diseñada para tener un impacto mínimo o nulo en la usabilidad del sitio.

##### Sanitizar al cerrar

Si quieres permanecer conectado a sitios particulares, puedes permitir excepciones en **Cookies y datos del sitio** → **Gestionar excepciones...**

- [x] Marca **Eliminar cookies y datos del sitio cuando se cierre Firefox**

Esto te protege de las cookies persistentes, pero no te protege contra las cookies adquiridas durante una sesión de navegación. Cuando esto está habilitado, se vuelve posible limpiar fácilmente las cookies de tu navegador simplemente reiniciando Firefox. Puedes establecer excepciones por sitio, si deseas permanecer conectado a un sitio particular que visites a menudo.

##### Telemetría

- [ ] Desmarca **Enviar datos técnicos y de interacción a Mozilla**
- [ ] Desmarca **Permitir recomendaciones de extensiones personalizadas**

#### Arkenfox (avanzado)

El proyecto [arkenfox user.js](https://github.com/arkenfox/user.js) proporciona un conjunto de opciones de configuración cuidadosamente consideradas que tienen como objetivo endurecer varios aspectos de Firefox. Te animamos a leer su [wiki](https://github.com/arkenfox/user.js/wiki) para obtener información sobre lo que hace cada preferencia. Arkenfox user.js también admite [parámetros configurables](https://github.com/arkenfox/user.js/wiki/4.1-Preferences).

## Brave

<div class="admonition recommendation" markdown>

![Logo de Brave](assets/images/browsers/brave.svg){ align=right }

**Brave** es un navegador basado en Chromium que incluye bloqueador de contenido y funciones de privacidad por defecto. Para la mayoría de las personas, Brave es una opción sencilla que no requiere modificaciones.

[:octicons-home-16: Página principal](https://brave.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://brave.com/privacy/browser){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.brave.com){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/brave/brave-browser){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://brave.com/download)
- [:simple-apple: macOS](https://brave.com/download)
- [:simple-linux: Linux](https://brave.com/download)

</details>

</div>

Brave incluye [Shields](https://support.brave.com/hc/articles/360022973471-What-is-Shields) que pueden proporcionar protecciones adicionales, pero ten en cuenta que añadir listas de filtros adicionales puede hacer que destaques más de otros usuarios de Brave. Deberías ajustar los ajustes de Shields para que sean lo agresivos posible sin romper los sitios que usas.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- No debe requerir modificaciones extensas para ser privado.
- Debe proporcionar protección anti-huella digital automática.
- Debe admitir estándares web modernos necesarios para la usabilidad.
- No debe tener funciones de «compartir» habilitadas por defecto.
- No debe recopilar telemetría por defecto.
- Debe ser de código abierto.
