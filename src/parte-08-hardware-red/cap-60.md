---
fuente: "upstream/privacyguides.org/docs/router.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: "Firmware del router"
icon: material/router-wireless
description: Sistemas operativos alternativos para securizar tu router o punto de acceso Wi-Fi.
cover: router.webp
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

A continuación se indican algunos sistemas operativos alternativos que se pueden usar en routers, puntos de acceso Wi-Fi, etc.

## OpenWrt

<div class="admonition recommendation" markdown>

![OpenWrt logo](assets/images/router/openwrt.svg#only-light){ align=right }
![OpenWrt logo](assets/images/router/openwrt-dark.svg#only-dark){ align=right }

**OpenWrt** es un sistema operativo basado en Linux; se utiliza principalmente en dispositivos embebidos para enrutar el tráfico de red. Incluye util-linux, uClibc y BusyBox. Todos los componentes se han optimizado para routers domésticos.

[:octicons-home-16: Página principal](https://openwrt.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://openwrt.org/docs/start){ .card-link title=Documentación}
[:octicons-code-16:](https://github.com/openwrt/openwrt){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://openwrt.org/donate){ .card-link title=Contribuir }

</details>

</div>

Puedes consultar la [tabla de hardware](https://openwrt.org/toh/start) de OpenWrt para comprobar si tu dispositivo es compatible.

## OPNsense

<div class="admonition recommendation" markdown>

![OPNsense logo](assets/images/router/opnsense.svg){ align=right }

**OPNsense** es una plataforma de cortafuegos y enrutamiento de código abierto basada en FreeBSD que incorpora muchas funciones avanzadas como la conformación del tráfico, el balanceo de carga y capacidades de VPN, con muchas más funciones disponibles en forma de plugins. OPNsense se despliega habitualmente como cortafuegos perimetral, router, punto de acceso inalámbrico, servidor DHCP, servidor DNS y punto final de VPN.

[:octicons-home-16: Página principal](https://opnsense.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.opnsense.org/index.html){ .card-link title=Documentación}
[:octicons-code-16:](https://github.com/opnsense){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://opnsense.org/donate){ .card-link title=Contribuir }

</details>

</div>

OPNsense se desarrolló originalmente como una bifurcación de [pfSense](https://en.wikipedia.org/wiki/PfSense), y ambos proyectos son conocidos por ser distribuciones de cortafuegos gratuitas y fiables que ofrecen funciones que a menudo solo se encuentran en cortafuegos comerciales caros. Lanzado en 2015, los desarrolladores de OPNsense [citaron](https://docs.opnsense.org/history/thefork.html) una serie de problemas de seguridad y de calidad del código en pfSense que consideraron que hacían necesaria una bifurcación del proyecto, así como preocupaciones sobre la adquisición mayoritaria de pfSense por parte de Netgate y la dirección futura del proyecto pfSense.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

- Debe ser de código abierto.
- Debe recibir actualizaciones periódicas.
- Debe admitir una amplia variedad de hardware.
