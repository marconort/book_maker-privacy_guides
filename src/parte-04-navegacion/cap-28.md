---
fuente: "upstream/privacyguides.org/docs/mobile-browsers.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Navegadores web respetuosos con la privacidad para Android e iOS"
titulo: "Navegadores móviles"
icon: material/cellphone-information
descripcion: Estos navegadores son los que actualmente recomendamos para la navegación estándar/no anónima en tu teléfono.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Estos son nuestros **navegadores web móviles** y configuraciones recomendados actualmente para la navegación estándar/no anónima. Si necesitas navegar por internet de forma anónima, deberías usar [Tor](cap-26.md) en su lugar.

## Brave

<div class="admonition recommendation" markdown>

![Logo de Brave](assets/images/browsers/brave.svg){ align=right }

**Navegador Brave** incluye un bloqueador de contenido integrado y [funciones de privacidad](https://brave.com/privacy-features), muchas de las cuales están habilitadas por defecto.

Brave está construido sobre el proyecto de navegador web Chromium, por lo que debería resultar familiar y tener problemas mínimos de compatibilidad con sitios web.

[:octicons-home-16: Página principal](https://brave.com){ .md-button .md-button--primary }
[:simple-torbrowser:](https://brave4u7jddbv7cyviptqjc7jusxh72uik7zt6adtckl5f4nwy2v72qd.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://brave.com/privacy/browser){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.brave.com){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/brave/brave-browser){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.brave.browser)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1052879175)
- [:simple-github: GitHub](https://github.com/brave/brave-browser/releases)
- [:simple-fdroid: F-Droid](https://brave-browser-apk-release.s3.brave.com/fdroid/repo/index.html)

</details>

</div>

### Configuración recomendada de Brave

El Navegador Tor es la única forma de navegar verdaderamente anónimamente por internet. Cuando usas Brave, recomendamos cambiar los siguientes ajustes para proteger tu privacidad de ciertas partes, pero todos los navegadores distintos del [Navegador Tor](cap-26.md#navegador-tor) serán rastreables por *alguien* de alguna forma u otra.

=== "Android"

    Estas opciones se pueden encontrar en :material-dots-vertical: → **Ajustes** → **Brave Shields y privacidad**.

=== "iOS"

    Estas opciones se pueden encontrar en :material-dots-horizontal: → **Todos los ajustes** → **Shields y privacidad**.

#### Ajustes globales predeterminados de Brave Shields

Brave incluye algunas medidas anti-huella digital en su función [Shields](https://support.brave.com/hc/articles/360022973471-What-is-Shields). Sugerimos configurar estas opciones [globalmente](https://support.brave.com/hc/articles/360023646212-How-do-I-configure-global-and-site-specific-Shields-settings) en todas las páginas que visites.

Las opciones de Shields se pueden degradar por sitio según sea necesario, pero por defecto recomendamos establecer lo siguiente:

=== "Android"

    <div class="annotate" markdown>

    - [x] Selecciona **Agresivo** en *Bloquear rastreadores y anuncios*
    - [x] Selecciona **Redirigir automáticamente páginas AMP**
    - [x] Selecciona **Redirigir automáticamente URLs de rastreo**
    - [x] Selecciona **Requerir que todas las conexiones usen HTTPS (estricto)** en *Actualizar conexiones a HTTPS*
    - [x] (Opcional) Selecciona **Bloquear scripts** (1)
    - [x] Selecciona **Bloquear cookies de terceros** en *Bloquear cookies*
    - [x] Selecciona **Bloquear huella digital**
    - [x] Selecciona **Evitar huella digital mediante ajustes de idioma**

    <details class="warning" markdown>
    <summary>Usar listas de filtros predeterminadas</summary>

    Brave te permite seleccionar filtros de contenido adicionales dentro del menú **Filtrado de contenido** o la página interna `brave://adblock`. Aconsejamos no usar esta función; en su lugar, mantén las listas de filtros predeterminadas. Usar listas extra hará que destaques de otros usuarios de Brave y también puede aumentar la superficie de ataque si hay un exploit en Brave y se añade una regla maliciosa a una de las listas que usas.

    </details>

    - [x] Selecciona **Pestañas del sitio cerradas** en *Auto Shred*

    </div>

    1. Esta opción desactiva JavaScript, lo que romperá muchos sitios. Para deshacerlo, puedes establecer excepciones por sitio tocando el icono de Escudo en la barra de direcciones y desmarcando este ajuste en *Controles avanzados*.

=== "iOS"

    <div class="annotate" markdown>

    - [x] Selecciona **Agresivo** en *Bloqueo de rastreadores y anuncios*
    - [x] Selecciona **Estricto** en *Actualizar conexiones a HTTPS*
    - [x] Selecciona **Redirigir automáticamente páginas AMP**
    - [x] Selecciona **Redirigir automáticamente URLs de rastreo**
    - [x] (Opcional) Selecciona **Bloquear scripts** (1)
    - [x] Selecciona **Bloquear huella digital**
    - [x] Selecciona **Pestañas del sitio cerradas** en *Auto Shred*

    <details class="warning" markdown>
    <summary>Usar listas de filtros predeterminadas</summary>

    Brave te permite seleccionar filtros de contenido adicionales dentro del menú **Filtrado de contenido**. Aconsejamos no usar esta función; en su lugar, mantén las listas de filtros predeterminadas. Usar listas extra hará que destaques de otros usuarios de Brave y también puede aumentar la superficie de ataque si hay un exploit en Brave y se añade una regla maliciosa a una de las listas que usas.

    </details>

    </div>

    1. Esta opción desactiva JavaScript, lo que romperá muchos sitios. Para deshacerlo, puedes establecer excepciones por sitio tocando el icono de Escudo en la barra de direcciones y desmarcando este ajuste en *Controles avanzados*.

#### Otros ajustes de privacidad

=== "Android"

    <div class="annotate" markdown>

    - [x] (Opcional) Selecciona **Sin protección** en *Navegación segura* (1)
    - [x] Selecciona **Desactivar UDP sin proxy** en [*Política de manejo de IP WebRTC*](https://support.brave.com/hc/articles/360017989132-How-do-I-change-my-Privacy-Settings#webrtc)
    - [ ] Desmarca **Permitir que los sitios comprueben si tienes métodos de pago guardados**
    - [x] Selecciona **No acelerar sitios con el motor V8 de Brave pero hacer Brave ligeramente más resistente a ataques**
    - [x] Selecciona **Cerrar pestañas al salir**
    - [ ] Desmarca **Permitir analíticas de producto que preservan la privacidad (P3A)**
    - [ ] Desmarca **Enviar informes de diagnóstico automáticamente**
    - [ ] Desmarca **Enviar ping de uso diario a Brave automáticamente**

    </div>

    1. La [implementación de Brave de Navegación segura](https://support.brave.com/hc/en-us/articles/15222663599629-Safe-Browsing-in-Brave) en Android **no** hace de proxy a las [solicitudes de red de Navegación segura](https://developers.google.com/safe-browsing/v4/update-api#checking-urls) como su contraparte de escritorio. Esto significa que tu dirección IP puede ser vista (y registrada) por Google. Ten en cuenta que Navegación segura no está disponible para dispositivos Android sin Google Play Services.

=== "iOS"

    - [ ] Desmarca **Permitir analíticas de producto que preservan la privacidad (P3A)**
    - [ ] Desmarca **Enviar ping de uso diario a Brave automáticamente**

## Safari (iOS)

<div class="admonition recommendation" markdown>

![Logo de Safari](assets/images/browsers/safari.svg){ align=right }

**Safari** es el navegador predeterminado en dispositivos Apple. Incluye funciones de privacidad como [Prevención de rastreo inteligente](https://webkit.org/blog/9521/intelligent-tracking-prevention-2-3/), que ayuda a bloquear rastreadores entre sitios.

[:octicons-home-16: Página principal](https://apple.com/safari){ .md-button .md-button--primary }
[:octicons-eye-16:](https://apple.com/legal/privacy/data/en/safari){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.apple.com/safari){ .card-link title="Documentación" }

</div>

Safari admite bloqueo de contenido a través de la API de Bloqueador de contenido, lo que permite usar extensiones como [AdGuard](cap-29.md#adguard) para Safari. Recomendamos desactivar la función «Ocultar mi correo» de iCloud si la usas, ya que puede crear confusión sobre qué dirección de correo estás usando.

### Configuración recomendada de Safari

Estas opciones se pueden encontrar en :gear: → **Ajustes** → **Safari**:

#### Privacidad y seguridad

- [x] Activa **Evitar rastreo entre sitios**
- [x] Activa **Ocultar dirección IP de los rastreadores**
- [ ] Desmarca **Permitir que los sitios comprueben si tienes métodos de pago guardados**

#### Avanzado

- [x] Selecciona **Bloquear todas las cookies** (o «Bloquear cookies de terceros» en versiones anteriores)

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas.

- Debe admitir bloqueo de contenido.
- No debe recopilar telemetría por defecto.
- Debe ser de código abierto (donde sea posible en plataformas móviles).
- Debe admitir estándares web modernos.
