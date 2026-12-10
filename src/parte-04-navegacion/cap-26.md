---
fuente: "upstream/privacyguides.org/docs/tor.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Navegador y red Tor: navegación web anónima"
titulo: "Navegador Tor"
icon: simple/torbrowser
descripcion: Protege tu navegación por internet de miradas indiscretas usando la red Tor, una red segura que elude la censura.
---

<!--
SPDX-FileCopyrightText: 2020-2026 Jonah Aragon
SPDX-FileCopyrightText: 2016-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }
- [:material-eye-outline: Vigilancia masiva](cap-03.md#programas-de-vigilancia-masiva){ .pg-blue }
- [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }

**Tor** es un grupo de servidores operados por voluntarios que te permite conectarte de forma gratuita y mejorar tu privacidad y seguridad en internet. Individuos y organizaciones también pueden compartir información a través de la red Tor con «servicios ocultos .onion» sin comprometer su privacidad. Debido a que el tráfico de Tor es difícil de bloquear y rastrear, Tor es una herramienta efectiva para eludir la censura.

[Visión detallada de Tor :material-arrow-right-drop-circle:](cap-26-anexo.md){ .md-button .md-button--primary }
[:material-movie-open-play-outline: Vídeo: Por qué necesitas Tor](https://www.privacyguides.org/videos/2025/03/02/why-you-need-tor){ .md-button }

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Antes de conectarte a Tor, asegúrate de haber leído nuestra [visión general](cap-26-anexo.md) sobre qué es Tor y cómo conectarte a él de forma segura. A menudo recomendamos conectarse a Tor a través de un [proveedor de VPN de confianza](cap-17-anexo.md), pero debes hacerlo **adecuadamente** para evitar disminuir tu anonimato.

</div>

Hay una variedad de formas de conectarse a la red Tor desde tu dispositivo, siendo la más comúnmente usada el **Navegador Tor**, un fork de Firefox diseñado para la navegación [:material-incognito: anónima](cap-03.md#anonimato-frente-a-privacidad){ .pg-purple } en ordenadores de escritorio y Android.

Algunas de estas aplicaciones son mejores que otras; tomar una determinación se reduce a tu modelo de amenazas. Si eres un usuario casual de Tor que no le preocupa que tu ISP recopile evidencia en tu contra, usar aplicaciones de navegador móvil como [Onion Browser](#onion-browser-ios) para acceder a la red Tor probablemente esté bien. Aumentar el número de personas que usan Tor a diario ayuda a reducir el mal estigma de Tor, y disminuye la calidad de las «listas de usuarios de Tor» que los ISP y gobiernos pueden compilar.

Si el anonimato completo es primordial para tu situación, **solo** deberías usar el cliente de Navegador Tor de escritorio, idealmente en una configuración [Whonix](cap-21-anexo.md#whonix) + [Qubes](cap-25.md) . Los navegadores móviles son menos comunes en Tor (y más identificables por huella digital como resultado), y otras configuraciones no están probadas tan rigurosamente contra la desanonimización.

## Navegador Tor

<div class="admonition recommendation" markdown>

![Logo del Navegador Tor](assets/images/browsers/tor.svg){ align=right }

El **Navegador Tor** es la mejor opción si necesitas anonimato, ya que te proporciona acceso a la red Tor y a los puentes (bridges), e incluye ajustes predeterminados y extensiones que se configuran automáticamente mediante los niveles de seguridad predeterminados: *Estándar*, *Más seguro* y *El más seguro*.

[:octicons-home-16: Página principal](https://torproject.org){ .md-button .md-button--primary }
[:simple-torbrowser:](http://2gzyxa5ihm7nsggfxnu52rck2vv4rvmdlkiu3zzui5du4xyclen53wid.onion){ .card-link title="Servicio Onion" }
[:octicons-info-16:](https://tb-manual.torproject.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.torproject.org/tpo/applications/tor-browser){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://donate.torproject.org){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.torproject.torbrowser)
- [:simple-android: Android](https://torproject.org/download/#android)
- [:fontawesome-brands-windows: Windows](https://torproject.org/download)
- [:simple-apple: macOS](https://torproject.org/download)
- [:simple-linux: Linux](https://torproject.org/download)

</details>

</div>

<div class="admonition danger" markdown>
<p class="admonition-title">Peligro</p>

**Nunca** deberías instalar extensiones adicionales en el Navegador Tor ni editar la configuración `about:config`, incluidas las que sugerimos para Firefox. Las extensiones de navegador y los ajustes no estándar te hacen destacar entre los demás en la red Tor, haciendo así tu navegador más fácil de [identificar por huella digital](https://support.torproject.org/glossary/browser-fingerprinting).

</div>

El Navegador Tor está diseñado para evitar la identificación por huella digital, o identificarte basándose en la configuración de tu navegador. Por tanto, es imperativo que **no** modifiques el navegador más allá de los [niveles de seguridad](https://tb-manual.torproject.org/security-settings) predeterminados. Al modificar el ajuste del nivel de seguridad, **debes** reiniciar siempre el navegador antes de continuar usándolo. De lo contrario, [los ajustes de seguridad pueden no aplicarse completamente](https://www.privacyguides.org/articles/2025/05/02/tor-security-slider-flaw), poniéndote en mayor riesgo de huella digital y exploits de lo que podrías esperar según el ajuste elegido.

Además de instalar el Navegador Tor directamente en tu ordenador, también hay sistemas operativos diseñados específicamente para conectarse a la red Tor como [Whonix](cap-21-anexo.md#whonix) en [Qubes OS](cap-25.md), que proporcionan una seguridad y protecciones aún mayores que el Navegador Tor estándar por sí solo.

## Onion Browser (iOS)

<div class="admonition recommendation" markdown>

![Logo de Onion Browser](assets/images/self-contained-networks/onion_browser.svg){ align=right }

**Onion Browser** es un navegador de código abierto que te permite navegar por la web de forma anónima a través de la red Tor en dispositivos iOS y está respaldado por el [Proyecto Tor](https://support.torproject.org/glossary/onion-browser).

[:octicons-home-16: Página principal](https://onionbrowser.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://onionbrowser.com/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://onionbrowser.com/faqs){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/OnionBrowser/OnionBrowser){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://onionbrowser.com/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-appstore: App Store](https://apps.apple.com/app/id519296448)

</details>

</div>

Onion Browser no proporciona los mismos niveles de protección de privacidad que el Navegador Tor en las plataformas de escritorio. Para uso casual es una forma perfectamente buena de acceder a servicios ocultos, pero si te preocupa que te rastreen o monitoricen adversarios avanzados, no deberías confiar en esto como una herramienta de anonimato.

[Cabe destacar](https://github.com/privacyguides/privacyguides.org/issues/2929) que Onion Browser no *garantiza* que todas las solicitudes vayan a través de Tor. Al usar la versión incorporada de Tor, [tu IP real **se filtrará** vía WebRTC y flujos de audio/vídeo](https://onionbrowser.com/faqs) debido a limitaciones de WebKit. Es *más seguro* usar Onion Browser junto con [Orbot](cap-35.md#orbot), pero esto sigue teniendo algunas limitaciones en iOS.
