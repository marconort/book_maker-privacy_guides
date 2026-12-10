---
fuente: "upstream/privacyguides.org/docs/self-hosting/dns-filtering.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Filtrado DNS
meta_title: "Soluciones DNS autoalojadas - Privacy Guides"
icon: material/dns
description: Para nuestros lectores más técnicos, autoalojar una solución DNS puede proporcionar filtrado para dispositivos no cubiertos por las soluciones DNS basadas en la nube.
cover: dns.webp
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

El **autoalojamiento de DNS** es útil para proporcionar [filtrado DNS](https://cloudflare.com/learning/access-management/what-is-dns-filtering) en plataformas controladas, como televisores inteligentes y otros dispositivos IoT, ya que no se necesita software en el lado del cliente. Ten en cuenta que las soluciones DNS que se indican a continuación normalmente están restringidas a tu hogar o red local, a menos que configures una configuración más avanzada.

## Sumideros DNS (DNS sinkholes)

Los [**sumideros DNS**](https://en.wikipedia.org/wiki/DNS_sinkhole) utilizan el filtrado DNS para bloquear contenido web no deseado, como anuncios.

### Pi-Hole

<div class="admonition recommendation" markdown>

![Pi-hole logo](../assets/images/self-hosting/pi-hole.svg){ align=right }

**Pi-hole** es un sumidero DNS de código abierto que cuenta con una interfaz web intuitiva para ver estadísticas y gestionar el contenido bloqueado. Pi-hole está diseñado para alojarse en una Raspberry Pi, pero no está limitado a ese hardware.

[:octicons-home-16: Página principal](https://pi-hole.net){ .md-button .md-button--primary }
[:octicons-eye-16:](https://pi-hole.net/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.pi-hole.net){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/pi-hole/pi-hole){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://pi-hole.net/donate){ .card-link title="Contribuir" }

</div>

### AdGuard Home

<div class="admonition recommendation" markdown>

![AdGuard Home logo](../assets/images/self-hosting/adguard-home.svg){ align=right }

**AdGuard Home** es un sumidero DNS de código abierto que cuenta con una interfaz web pulida para ver estadísticas y gestionar el contenido bloqueado.

[:octicons-home-16: Página principal](https://adguard.com/adguard-home/overview.html){ .md-button .md-button--primary }
[:octicons-eye-16:](https://adguard.com/privacy/home.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/AdguardTeam/AdGuardHome/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/AdguardTeam/AdGuardHome){ .card-link title="Código fuente" }

</div>
