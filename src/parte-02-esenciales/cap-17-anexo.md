---
fuente: "upstream/privacyguides.org/docs/vpn.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Recomendaciones y comparativa de servicios VPN privados, sin patrocinadores ni anuncios"
titulo: "Servicios VPN"
icon: material/vpn
descripcion: Los mejores servicios VPN para proteger tu privacidad y seguridad en línea. Encuentra aquí un proveedor que no vaya a espiarte.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Si buscas *privacidad* adicional de tu ISP o en una red Wi-Fi pública, una **VPN** puede ser la solución para ti.

<div class="admonition danger" markdown>
<p class="admonition-title">Las VPN no proporcionan anonimato</p>

Usar una VPN **no** mantendrá anónimas tus hábitos de navegación, ni añadirá seguridad adicional al tráfico no seguro (HTTP).

Si buscas **anonimato**, deberías usar el Navegador Tor. Si buscas **seguridad** adicional, siempre deberías asegurarte de que te estás conectando a sitios web usando HTTPS. Una VPN no es un sustituto de las buenas prácticas de seguridad.

[Introducción al Navegador Tor](cap-26.md#navegador-tor){ .md-button .md-button--primary } [Mitos y FAQ de Tor](cap-26-anexo.md){ .md-button }

</div>

[Visión detallada de las VPN :material-arrow-right-drop-circle:](cap-17.md){ .md-button }

## Proveedores recomendados

Nuestros proveedores recomendados usan cifrado, admiten WireGuard y OpenVPN, y tienen una política de no registro. Lee nuestra [lista completa de criterios](#criterios) para más información.

| Proveedor | Países | WireGuard | Reenvío de puertos | IPv6 | Pagos anónimos |
|---|---|---|---|---|---|
| [Proton](#proton-vpn) | 127+ | :material-check:{ .pg-green } | :material-alert-outline:{ .pg-orange } Soporte parcial | :material-information-outline:{ .pg-blue } Soporte limitado | Efectivo |
| [IVPN](#ivpn) | 41+ | :material-check:{ .pg-green } | :material-alert-outline:{ .pg-orange } | :material-information-outline:{ .pg-blue } Solo saliente | Monero Efectivo |
| [Mullvad](#mullvad) | 49+ | :material-check:{ .pg-green } | :material-alert-outline:{ .pg-orange } | :material-check:{ .pg-green } | Monero Efectivo |

### Proton VPN

<div class="admonition recommendation" markdown>

![Logo de Proton VPN](assets/images/vpn/protonvpn.svg){ align=right }

**Proton VPN** es un competidor sólido en el espacio de las VPN, y han estado en operación desde 2016. Proton AG tiene su sede en Suiza y ofrece un nivel gratuito limitado, así como una opción premium más completa.

[:octicons-home-16: Página principal](https://protonvpn.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://protonvpn.com/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://protonvpn.com/support){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ProtonVPN){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=ch.protonvpn.android)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1437005085)
- [:simple-github: GitHub](https://github.com/ProtonVPN/android-app/releases)
- [:fontawesome-brands-windows: Windows](https://protonvpn.com/download-windows)
- [:simple-apple: macOS](https://protonvpn.com/download-macos)
- [:simple-linux: Linux](https://protonvpn.com/support/linux-vpn-setup)

</details>

</div>

#### :material-check:{ .pg-green } 127 países

Proton VPN tiene [servidores en 127 países](https://protonvpn.com/vpn-servers)(1) o [10](https://protonvpn.com/support/how-to-create-free-vpn-account) si usas su [plan gratuito](https://protonvpn.com/blog/product-roadmap-winter-2025-2026).(2) Elegir un proveedor de VPN con un servidor más cercano a ti reducirá la latencia del tráfico de red que envías. Esto se debe a una ruta más corta (menos saltos) hasta el destino.
{ .annotate }

1. De los cuales al menos 71 son servidores virtuales, lo que significa que tu IP aparecerá desde el país pero el servidor está en otro. 12 ubicaciones más tienen tanto servidores físicos como virtuales. [Fuente](https://protonvpn.com/support/how-smart-routing-works)
2. Última comprobación: 2025-10-28

También creemos que es mejor para la seguridad de las claves privadas del proveedor de VPN si usan [servidores dedicados](https://es.wikipedia.org/wiki/Alojamiento_dedicado), en lugar de soluciones compartidas más baratas (con otros clientes) como [servidores privados virtuales](https://es.wikipedia.org/wiki/Servidor_privado_virtual).

#### :material-check:{ .pg-green } Auditoría independiente

El investigador de seguridad independiente Ruben Santamarta realizó auditorías para las [extensiones de navegador](https://drive.proton.me/urls/RWDD2SHT98#v7ZrwNcafkG8) y las [aplicaciones](https://drive.proton.me/urls/RVW8TXG484#uTXX5Fc9GADo) de Proton VPN en septiembre de 2024 y enero de 2025, respectivamente. La infraestructura de Proton VPN ha sido sometida a [auditorías anuales](https://protonvpn.com/blog/no-logs-audit) por Securitum desde 2022.

Anteriormente, Proton VPN fue sometida a una auditoría independiente por SEC Consult en enero de 2020. SEC Consult encontró algunas vulnerabilidades de riesgo medio y bajo en las aplicaciones de Proton VPN para Windows, Android e iOS, todas las cuales fueron «adecuadamente corregidas» por Proton VPN antes de que se publicaran los informes. Ninguno de los problemas identificados habría proporcionado a un atacante acceso remoto a tu dispositivo o tráfico.

#### :material-check:{ .pg-green } Clientes de código abierto

Proton VPN proporciona el código fuente de sus clientes de escritorio y móviles en su [organización de GitHub](https://github.com/ProtonVPN).

#### :material-check:{ .pg-green } Acepta efectivo

Proton VPN, además de aceptar tarjetas de crédito/débito, PayPal y [Bitcoin](cap-43.md#otras-monedas-bitcoin-ethereum-etc), también acepta **efectivo/moneda local** como forma anónima de pago.

#### :material-check:{ .pg-green } Soporte para WireGuard

Proton VPN admite el protocolo WireGuard®. [WireGuard](https://wireguard.com) es un protocolo más nuevo que usa [criptografía](https://wireguard.com/protocol) de vanguardia. Además, WireGuard aims a ser más simple y con mejor rendimiento.

Proton VPN [recomienda](https://protonvpn.com/blog/wireguard) el uso de WireGuard con su servicio. Proton VPN también ofrece un generador de configuración WireGuard para usar con las [aplicaciones](https://wireguard.com/install) oficiales de WireGuard.

#### :material-alert-outline:{ .pg-orange } Soporte limitado de IPv6

Proton [ahora admite IPv6](https://protonvpn.com/support/prevent-ipv6-vpn-leaks) en su extensión de navegador y cliente Linux, pero solo el 80% de sus servidores son compatibles con IPv6. En otras plataformas, el cliente de Proton VPN bloqueará todo el tráfico saliente IPv6, por lo que no tienes que preocuparte de que tu dirección IPv6 se filtre, pero no podrás conectarte a ningún sitio solo IPv6, ni podrás conectarte a Proton VPN desde una red solo IPv6.

#### :material-information-outline:{ .pg-info } Reenvío remoto de puertos

Proton VPN actualmente solo admite [reenvío de puertos](https://protonvpn.com/support/port-forwarding) remoto efímero vía NAT-PMP, con tiempos de arrendamiento de 60 segundos. Las aplicaciones oficiales de Windows y Linux proporcionan una opción de fácil acceso para ello, mientras que en otros sistemas operativos necesitarás ejecutar tu propio [cliente NAT-PMP](https://protonvpn.com/support/port-forwarding-manual-setup). Las aplicaciones de torrent a menudo admiten NAT-PMP de forma nativa.

#### :material-information-outline:{ .pg-blue } Anti-censura

Proton VPN tiene su protocolo [Stealth](https://protonvpn.com/blog/stealth-vpn-protocol) que *puede* ayudar en situaciones donde protocolos VPN como OpenVPN o WireGuard están bloqueados con diversas técnicas rudimentarias. Stealth encapsula el túnel VPN en una sesión TLS para parecer tráfico de internet más genérico.

Desafortunadamente, no funciona muy bien en países donde se despliegan filtros sofisticados que analizan todo el tráfico saliente en un intento de descubrir túneles cifrados. Stealth está disponible en Android, iOS, Windows y macOS, pero aún no está disponible en Linux.

#### :material-check:{ .pg-green } Clientes móviles

Proton VPN ha publicado clientes para [App Store](https://apps.apple.com/app/id1437005085) y [Google Play](https://play.google.com/store/apps/details?id=ch.protonvpn.android), ambos admitiendo una interfaz fácil de usar en lugar de requerir que configures manualmente tu conexión WireGuard. El cliente de Android también está disponible en [GitHub](https://github.com/ProtonVPN/android-app/releases).

<div class="admonition warning" markdown>
<p class="admonition-title">Cómo desactivar el compartir telemetría</p>

En Android, Proton oculta la configuración de telemetría bajo el menú de ajustes «**Ayúdanos a luchar contra la censura**» engañosamente etiquetado en el panel de configuración. En otras plataformas esta configuración se puede encontrar bajo el menú «**Estadísticas de uso**».

Estamos señalando esto porque, aunque no necesariamente recomendamos en contra de compartir estadísticas de uso anónimas con los desarrolladores, es importante que esta configuración sea fácil de encontrar y esté claramente etiquetada.

</div>

#### :material-alert-outline:{ .pg-orange } Notas adicionales

Los clientes de Proton VPN admiten autenticación de dos factores en todas las plataformas. Proton VPN tiene sus propios servidores y centros de datos en Suiza, Islandia y Suecia. Ofrecen bloqueo de contenido y bloqueo de malware conocido con su servicio DNS. Además, Proton VPN también ofrece servidores «Tor» que te permiten conectarte fácilmente a sitios onion, pero seguimos recomendando encarecidamente usar [el Navegador Tor oficial](cap-26.md#navegador-tor) para este propósito.

##### La función kill switch proporciona protecciones pobres en macOS

El kill switch de Proton VPN en macOS no bloquea ningún tráfico cuando te desconectas intencionadamente de la VPN, *incluido cuando te desconectas cambiando de servidor.* No deberías hacer ninguna conexión sensible mientras la VPN está apagada, ni al cambiar de servidor. Solo está diseñado para evitar fugas de tráfico en caso de una desconexión inesperada de la VPN, que sigue siendo una función útil, pero no proporciona el mismo nivel de protección que un kill switch que bloquea todo el tráfico cuando la VPN está apagada.

Además, pueden producirse [fallos del sistema](https://protonvpn.com/support/macos-t2-chip-kill-switch) en Macs basados en Intel al usar el kill switch de la VPN. Si requieres esta función y usas un Mac con chip Intel, deberías considerar usar otro servicio VPN.

### IVPN

<div class="admonition recommendation" markdown>

![Logo de IVPN](assets/images/vpn/ivpn.svg){ align=right }

**IVPN** es otro proveedor de VPN premium, y ha estado en operación desde 2009. IVPN tiene su sede en Gibraltar y no ofrece prueba gratuita.

[:octicons-home-16: Página principal](https://ivpn.net){ .md-button .md-button--primary }
[:octicons-eye-16:](https://ivpn.net/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://ivpn.net/knowledgebase/general){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ivpn){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-appstore: App Store](https://apps.apple.com/app/id1193122683)
- [:octicons-moon-16: Accrescent](https://accrescent.app/app/net.ivpn.client)
- [:simple-github: GitHub](https://github.com/ivpn/android-app/releases)
- [:fontawesome-brands-windows: Windows](https://ivpn.net/apps-windows)
- [:simple-apple: macOS](https://ivpn.net/apps-macos)
- [:simple-linux: Linux](https://ivpn.net/apps-linux)

</details>

</div>

#### :material-check:{ .pg-green } 41 países

IVPN tiene [servidores en 41 países](https://ivpn.net/status).(1) Elegir un proveedor de VPN con un servidor más cercano a ti reducirá la latencia del tráfico de red que envías. Esto se debe a una ruta más corta (menos saltos) hasta el destino.
{ .annotate }

1. Última comprobación: 2025-10-28

#### :material-check:{ .pg-green } Auditoría independiente

IVPN ha tenido múltiples [auditorías independientes](https://ivpn.net/en/blog/tags/audit) desde 2019 y ha anunciado públicamente su compromiso con las [auditorías de seguridad anuales](https://ivpn.net/blog/ivpn-apps-security-audit-concluded).

#### :material-check:{ .pg-green } Clientes de código abierto

Desde febrero de 2020 [las aplicaciones de IVPN son ahora de código abierto](https://ivpn.net/blog/ivpn-applications-are-now-open-source). El código fuente se puede obtener de su [organización de GitHub](https://github.com/ivpn).

#### :material-check:{ .pg-green } Acepta efectivo y Monero

Además de aceptar tarjetas de crédito/débito y PayPal, IVPN acepta Bitcoin, **Monero** y **efectivo/moneda local** (en planes anuales) como formas anónimas de pago. También puedes comprar [tarjetas prepago](https://ivpn.net/knowledgebase/billing/voucher-cards-faq) con códigos de canje.

#### :material-check:{ .pg-green } Soporte para WireGuard

IVPN admite el protocolo WireGuard®. [WireGuard](https://wireguard.com) es un protocolo más nuevo que usa [criptografía](https://wireguard.com/protocol) de vanguardia. Además, WireGuard aims a ser más simple y con mejor rendimiento.

IVPN [recomienda](https://ivpn.net/wireguard) el uso de WireGuard con su servicio y, como tal, el protocolo es el predeterminado en todas las aplicaciones de IVPN. IVPN también ofrece un generador de configuración WireGuard para usar con las [aplicaciones](https://wireguard.com/install) oficiales de WireGuard.

#### :material-information-outline:{ .pg-blue } Soporte IPv6

IVPN te permite [conectarte a servicios usando IPv6](https://ivpn.net/knowledgebase/general/do-you-support-ipv6) pero no permite conectarte desde un dispositivo usando una dirección IPv6.

#### :material-alert-outline:{ .pg-orange } Reenvío remoto de puertos

IVPN anteriormente admitía reenvío de puertos, pero eliminó la opción en [junio de 2023](https://ivpn.net/blog/gradual-removal-of-port-forwarding). La falta de esta función podría impactar negativamente ciertas aplicaciones, especialmente aplicaciones peer-to-peer como clientes de torrent.

#### :material-check:{ .pg-green } Anti-censura

IVPN tiene modos de ofuscación usando [V2Ray](https://v2ray.com/en/index) que ayuda en situaciones donde protocolos VPN como OpenVPN o WireGuard están bloqueados. Tiene dos modos donde puede usar [VMess](https://guide.v2fly.org/en_US/basics/vmess) sobre conexiones QUIC o TCP. QUIC es un protocolo moderno con mejor control de congestión y, por tanto, puede ser más rápido con latencia reducida. El modo TCP hace que tus datos parezcan tráfico HTTP regular.

#### :material-check:{ .pg-green } Clientes móviles

IVPN ha publicado clientes para [App Store](https://apps.apple.com/app/id1193122683) y Android, ambos admitiendo una interfaz fácil de usar en lugar de requerir que configures manualmente tu conexión WireGuard. El cliente de Android también está disponible en [GitHub](https://github.com/ivpn/android-app/releases).

#### :material-information-outline:{ .pg-blue } Notas adicionales

Los clientes de IVPN admiten autenticación de dos factores. IVPN también proporciona funcionalidad «[AntiTracker](https://ivpn.net/antitracker)», que bloquea redes publicitarias y rastreadores a nivel de red.

### Mullvad

<div class="admonition recommendation" markdown>

![Logo de Mullvad](assets/images/vpn/mullvad.svg){ align=right }

**Mullvad** es una VPN rápida y económica con un serio enfoque en la transparencia y la seguridad. Han estado en operación desde 2009. Mullvad tiene su sede en Suecia y ofrece una garantía de devolución de dinero de 14 días para los [métodos de pago](https://mullvad.net/en/help/refunds) que lo permitan.

[:octicons-home-16: Página principal](https://mullvad.net){ .md-button .md-button--primary }
[:simple-torbrowser:](http://o54hon2e2vj6c7m3aqqu6uyece65by3vgoxxhlqlsvkmacw6a7m7kiad.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://mullvad.net/en/help/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://mullvad.net/en/help){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/mullvad){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=net.mullvad.mullvadvpn)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1488466513)
- [:simple-github: GitHub](https://github.com/mullvad/mullvadvpn-app/releases)
- [:fontawesome-brands-windows: Windows](https://mullvad.net/en/download/windows)
- [:simple-apple: macOS](https://mullvad.net/en/download/macos)
- [:simple-linux: Linux](https://mullvad.net/en/download/linux)

</details>

</div>

#### :material-check:{ .pg-green } 49 países

Mullvad tiene [servidores en 49 países](https://mullvad.net/servers).(1) Elegir un proveedor de VPN con un servidor más cercano a ti reducirá la latencia del tráfico de red que envías. Esto se debe a una ruta más corta (menos saltos) hasta el destino.
{ .annotate }

1. Última comprobación: 2025-10-28

#### :material-check:{ .pg-green } Auditoría independiente

Mullvad ha tenido múltiples [auditorías independientes](https://mullvad.net/en/blog/tag/audits) y ha anunciado públicamente sus esfuerzos por realizar [auditorías anuales](https://mullvad.net/en/blog/no-pii-or-privacy-leaks-found-cure53s-infrastructure-audit) de sus aplicaciones e infraestructura.

#### :material-check:{ .pg-green } Clientes de código abierto

Mullvad proporciona el código fuente de sus clientes de escritorio y móviles en su [organización de GitHub](https://github.com/mullvad/mullvadvpn-app).

#### :material-check:{ .pg-green } Acepta efectivo y Monero

Mullvad, además de aceptar tarjetas de crédito/débito y PayPal, acepta Bitcoin, Bitcoin Cash, **Monero** y **efectivo/moneda local** como formas anónimas de pago. También puedes comprar [tarjetas prepago](https://mullvad.net/en/help/partnerships-and-resellers) con códigos de canje. Mullvad también acepta Swish y transferencias bancarias, así como algunos sistemas de pago europeos.

#### :material-check:{ .pg-green } Soporte para WireGuard

Mullvad admite el protocolo WireGuard®. [WireGuard](https://wireguard.com) es un protocolo más nuevo que usa [criptografía](https://wireguard.com/protocol) de vanguardia. Además, WireGuard aims a ser más simple y con mejor rendimiento.

Mullvad [recomienda](https://mullvad.net/en/help/why-wireguard) el uso de WireGuard con su servicio. Es el único protocolo admitido en sus aplicaciones móviles, y sus aplicaciones de escritorio [perderán el soporte para OpenVPN](https://mullvad.net/en/blog/reminder-that-openvpn-is-being-removed) en 2025. Además, sus servidores dejarán de aceptar conexiones OpenVPN el 15 de enero de 2026.
Mullvad también ofrece un generador de configuración WireGuard para usar con las [aplicaciones](https://wireguard.com/install) oficiales de WireGuard.

#### :material-check:{ .pg-green } Soporte IPv6

Mullvad te permite [acceder a servicios alojados en IPv6](https://mullvad.net/en/blog/2014/9/15/ipv6-support) y conectarte desde un dispositivo usando una dirección IPv6.

#### :material-alert-outline:{ .pg-orange } Reenvío remoto de puertos

Mullvad anteriormente admitía reenvío de puertos, pero eliminó la opción en [mayo de 2023](https://mullvad.net/en/blog/2023/5/29/removing-the-support-for-forwarded-ports). La falta de esta función podría impactar negativamente ciertas aplicaciones, especialmente aplicaciones peer-to-peer como clientes de torrent.

#### :material-check:{ .pg-green } Anti-censura

Mullvad ofrece varias funciones para ayudar a eludir la censura y acceder a internet libremente:

- **Modos de ofuscación**: Mullvad tiene dos modos de ofuscación incorporados: «UDP-over-TCP» y ["WireGuard sobre Shadowsocks"](https://mullvad.net/en/blog/introducing-shadowsocks-obfuscation-for-wireguard). Estos modos disfrazan tu tráfico VPN como tráfico web regular, dificultando que los censores lo detecten y bloqueen.
- **Ofuscación avanzada con Shadowsocks y v2ray**: Para usuarios más avanzados, Mullvad proporciona una guía sobre cómo usar el plugin [Shadowsocks con v2ray](https://mullvad.net/en/help/shadowsocks-with-v2ray) con los clientes de Mullvad.
- **IPs de servidor personalizadas**: Para contrarrestar el bloqueo de IP, puedes solicitar IPs de servidor personalizadas al equipo de soporte de Mullvad.
- **Puentes y proxies**: Mullvad también te permite usar puentes o proxies para llegar a su API (necesaria para la autenticación), lo que puede ayudar a eludir intentos de censura que bloquean el acceso a la propia API.

#### :material-check:{ .pg-green } Clientes móviles

Mullvad ha publicado clientes para [App Store](https://apps.apple.com/app/id1488466513) y [Google Play](https://play.google.com/store/apps/details?id=net.mullvad.mullvadvpn), ambos admitiendo una interfaz fácil de usar en lugar de requerir que configures manualmente tu conexión WireGuard. El cliente de Android también está disponible en [GitHub](https://github.com/mullvad/mullvadvpn-app/releases).

#### :material-information-outline:{ .pg-blue } Notas adicionales

Mullvad es muy transparente sobre qué nodos [poseen o alquilan](https://mullvad.net/en/servers). También proporcionan la opción de habilitar la Defensa Contra Análisis de Tráfico Guiado por IA ([DAITA](https://mullvad.net/en/blog/daita-defense-against-ai-guided-traffic-analysis)) en sus aplicaciones. DAITA protege contra la amenaza del análisis de tráfico avanzado que se puede usar para conectar patrones en el tráfico VPN con sitios web específicos.

## Criterios

<div class="admonition danger" markdown>
<p class="admonition-title">Peligro</p>

Es importante señalar que usar un proveedor de VPN no te hará anónimo, pero te dará mejor privacidad en ciertas situaciones. Una VPN no es una herramienta para actividades ilegales. No confíes en una política de «no registro».

</div>

**Ten en cuenta que no estamos afiliados a ninguno de los proveedores que recomendamos. Esto nos permite proporcionar recomendaciones completamente objetivas.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para cualquier proveedor de VPN que desee ser recomendado, incluyendo cifrado fuerte, auditorías de seguridad independientes, tecnología moderna y más. Te sugerimos que te familiarices con esta lista antes de elegir un proveedor de VPN, y que realices tu propia investigación para asegurarte de que el proveedor que elijas sea lo más confiable posible.

### Tecnología

Requerimos que nuestros proveedores recomendados admitan tecnologías modernas actualmente disponibles para las VPN.

**Mínimo para calificar:**

- Debe proporcionar archivos de configuración estándar que se puedan usar en un cliente genérico de código abierto como las aplicaciones de WireGuard.
- Soporte para protocolos robustos como WireGuard.
- Kill switch funcional incorporado en los clientes proporcionados por el servicio en nuestras plataformas [de escritorio](cap-21.md) y [móvil](cap-23-anexo-a.md) recomendadas.
- Soporte multi-salto. El multi-salto es importante para mantener los datos privados en caso de que un solo nodo se vea comprometido.
- Si se proporcionan clientes VPN, deberían ser [de código abierto](https://es.wikipedia.org/wiki/C%C3%B3digo_abierto).
- Características de resistencia a la censura diseñadas para eludir cortafuegos sin DPI.

**Caso óptimo:**

- Kill switch en todas las principales plataformas con opciones altamente configurables.
- Clientes VPN fáciles de usar.
- Soporte [IPv6](https://es.wikipedia.org/wiki/IPv6).
- Capacidad de [reenvío remoto de puertos](https://es.wikipedia.org/wiki/Redirecci%C3%B3n_de_puertos#Reenv%C3%ADo_remoto_de_puertos) ayuda a crear conexiones al usar software de compartición de archivos P2P ([Peer-to-Peer](https://es.wikipedia.org/wiki/Peer-to-peer)) o al alojar un servidor.
- Tecnología de ofuscación que camufla la verdadera naturaleza del tráfico de internet, diseñada para eludir métodos avanzados de censura en internet como la DPI.

### Privacidad

Preferimos que nuestros proveedores recomendados recopilen la menor cantidad de datos posible. No recopilar información personal en el registro, y aceptar formas anónimas de pago son requisitos.

**Mínimo para calificar:**

- [Criptomoneda anónima](cap-39.md) **o** opción de pago en efectivo.
- No se requiere información personal para registrarse: solo nombre de usuario, contraseña y correo como máximo.

**Caso óptimo:**

- Acepta múltiples [opciones de pago anónimas](cap-43.md).
- No se acepta ninguna información personal (nombre de usuario autogenerado, no se requiere correo, etc.).

### Seguridad

Una VPN es inútil si ni siquiera puede proporcionar una seguridad adecuada. Requerimos que todos nuestros proveedores recomendados cumplan con los estándares de seguridad actuales. Idealmente, usarían esquemas de cifrado más a prueba de futuro por defecto. También requerimos que una tercera parte independiente audite la seguridad del proveedor, idealmente de manera muy exhaustiva y de forma repetida (anual).

**Mínimo para calificar:**

- Esquemas de cifrado robustos: OpenVPN con autenticación SHA-256; handshake RSA-2048 o mejor; cifrado de datos AES-256-GCM o AES-256-CBC.
- Secreto hacia adelante.
- Auditorías de seguridad publicadas de una firma第三 parte reputada.
- Servidores VPN que usen cifrado de disco completo o sean solo RAM.

**Caso óptimo:**

- Cifrado más robusto: RSA-4096.
- Cifrado opcional resistente a la computación cuántica.
- Auditorías de seguridad exhaustivas publicadas de una firma tercera parte reputada.
- Programas de recompensa por errores (bug-bounty) y/o un proceso coordinado de divulgación de vulnerabilidades.
- Servidores VPN solo RAM.

### Confianza

No confiarías tus finanzas a alguien con una identidad falsa, así que ¿por qué confiarles tus datos de internet? Requerimos que nuestros proveedores recomendados sean públicos sobre su propiedad o liderazgo. También nos gustaría ver informes de transparencia frecuentes, especialmente en lo que respecta a cómo se gestionan las solicitudes gubernamentales.

**Mínimo para calificar:**

- Liderazgo o propiedad público.
- Empresa basada en una jurisdicción donde no se le pueda forzar a hacer registro secreto.

**Caso óptimo:**

- Liderazgo público.
- Informes de transparencia frecuentes.

### Marketing

Con los proveedores de VPN que recomendamos nos gusta ver un marketing responsable.

**Mínimo para calificar:**

- Debe autoalojar analíticas (es decir, sin Google Analytics).

No debe tener ningún marketing irresponsable:

- Hacer garantías de proteger el anonimato al 100%. Cuando alguien afirma que algo es 100% significa que no hay certeza de fallo. Sabemos que la gente puede desanonimizarse bastante fácilmente de varias maneras, por ejemplo:
    - Reutilizar información personal (por ejemplo, cuentas de correo, seudónimos únicos, etc.) a las que accedieron sin software de anonimato (Tor, VPN, etc.)
    - [Huella digital del navegador](https://es.wikipedia.org/wiki/Huella_digital#Huella_digital_del_navegador)
- Afirmar que una VPN de circuito único es «más anónima» que Tor, que es un circuito de tres o más saltos que cambia regularmente.
- Usar lenguaje responsable: es decir, está bien decir que una VPN está «desconectada» o «no conectada», sin embargo afirmar que alguien está «expuesto», «vulnerable» o «comprometido» es un uso innecesario de lenguaje alarmista que puede ser incorrecto.

**Caso óptimo:**

Marketing responsable que sea tanto educativo como útil para el consumidor podría incluir:

- Una comparación precisa de cuándo se debería usar [Tor](cap-26.md) en su lugar.
- Disponibilidad del sitio web del proveedor de VPN a través de un [servicio .onion](https://es.wikipedia.org/wiki/.onion)

### Funcionalidad adicional

Aunque no son requisitos estrictos, hay algunos otros factores que tuvimos en cuenta al determinar qué proveedores recomendar. Estos incluyen la funcionalidad de bloqueo de contenido, los canarios de garantías (warrant canaries), el excelente soporte al cliente, el número de conexiones simultáneas permitidas, etc.
