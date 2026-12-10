---
fuente: "upstream/privacyguides.org/docs/alternative-networks.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Redes alternativas"
icon: material/vector-polygon
descripcion: Estas herramientas te permiten acceder a redes distintas de la World Wide Web.
---

<!--
SPDX-FileCopyrightText: 2020-2026 Jonah Aragon
SPDX-FileCopyrightText: 2016-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-eye-outline: Vigilancia masiva](cap-03.md#programas-de-vigilancia-masiva){ .pg-blue }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

## Redes de anonimización

Cuando se trata de redes de anonimización, queremos señalar especialmente que [Tor](cap-26-anexo.md) es nuestra mejor opción. Es con diferencia la red anónima más utilizada, robustamente estudiada y activamente desarrollada. Usar otras redes podría ser más probable que ponga en peligro tu [:material-incognito: anonimato](cap-03.md#anonimato-frente-a-privacidad){ .pg-purple }, a menos que sepas lo que estás haciendo.

### Tor

<div class="admonition recommendation" markdown>

![Logo de Tor](assets/images/self-contained-networks/tor.svg){ align=right }

La **red Tor** es un grupo de servidores operados por voluntarios que te permite conectarte de forma gratuita y mejorar tu privacidad y seguridad en internet. Individuos y organizaciones también pueden compartir información a través de la red Tor con «servicios ocultos .onion» sin comprometer su privacidad. Debido a que el tráfico de Tor es difícil de bloquear y rastrear, Tor es una herramienta efectiva para eludir la [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }.

[:octicons-home-16:](https://torproject.org){ .card-link title="Página principal" }
[:simple-torbrowser:](http://2gzyxa5ihm7nsggfxnu52rck2vv4rvmdlkiu3zzui5du4xyclen53wid.onion){ .card-link title="Servicio Onion" }
[:octicons-info-16:](https://tb-manual.torproject.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.torproject.org/tpo/core/tor){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://donate.torproject.org){ .card-link title="Contribuir" }

</div>

La forma recomendada de acceder a la red Tor es a través del Navegador Tor oficial, que hemos cubierto con más detalle en una página dedicada:

[Información del Navegador Tor :material-arrow-right-drop-circle:](cap-26.md){ .md-button .md-button--primary } [Visión detallada de Tor :material-arrow-right-drop-circle:](cap-26-anexo.md){ .md-button }

Puedes acceder a la red Tor usando otras herramientas; tomar esta determinación se reduce a tu modelo de amenazas. Si eres un usuario casual de Tor al que no le preocupa que tu ISP recopile evidencia en tu contra, usar aplicaciones como [Orbot](#orbot) o aplicaciones de navegador móvil para acceder a la red Tor probablemente esté bien. Aumentar el número de personas que usan Tor a diario ayuda a reducir el mal estigma de Tor, y disminuye la calidad de las «listas de usuarios de Tor» que los ISP y gobiernos pueden compilar.

<div class="admonition example" markdown>
<p class="admonition-title">¡Pruébalo!</p>

Puedes probar a conectarte a *Privacy Guides* vía Tor en [xoe4vn5uwdztif6goazfbmogh6wh5jc4up35bqdflu6bkdc5cas5vjqd.onion](http://www.xoe4vn5uwdztif6goazfbmogh6wh5jc4up35bqdflu6bkdc5cas5vjqd.onion).

</div>

#### Orbot

<div class="admonition recommendation" markdown>

![Logo de Orbot](assets/images/self-contained-networks/orbot.svg){ align=right }

**Orbot** es una aplicación móvil que enruta el tráfico de cualquier aplicación en tu dispositivo a través de la red Tor.

[:octicons-home-16: Página principal](https://orbot.app){ .md-button .md-button--primary }
[:octicons-eye-16:](https://orbot.app/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://orbot.app/faqs){ .card-link title="Documentación" }
[:octicons-code-16:](https://orbot.app/code){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://orbot.app/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.torproject.android)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1609461599)
- [:simple-github: GitHub](https://github.com/guardianproject/orbot/releases)
- [:simple-fdroid: F-Droid](https://guardianproject.info/fdroid)

</details>

</div>

Anteriormente recomendábamos habilitar la preferencia *Isolate Destination Address* en los ajustes de Orbot. Aunque este ajuste puede mejorar teóricamente la privacidad al forzar el uso de un circuito diferente para cada dirección IP a la que te conectas, no proporciona una ventaja práctica para la mayoría de las aplicaciones (especialmente la navegación web), puede venir con una penalización de rendimiento significativa, y aumenta la carga en la red Tor. Ya no recomendamos ajustar este ajuste desde su valor predeterminado a menos que sepas que lo necesitas.[^1]

=== "Android"

    Orbot puede hacer de proxy para aplicaciones individuales si admiten proxy SOCKS o HTTP. También puede hacer de proxy para todas tus conexiones de red usando [VpnService](https://developer.android.com/reference/android/net/VpnService) y se puede usar con el kill switch de VPN en :gear: **Ajustes** → **Red e internet** → **VPN** → :gear: → **Bloquear conexiones sin VPN**.

    Orbot a menudo está desactualizado en Google Play y en el repositorio F-Droid del Guardian Project, así que considera descargarlo directamente desde el repositorio de GitHub en su lugar. Todas las versiones están firmadas usando la misma firma, por lo que deberían ser compatibles entre sí.

=== "iOS"

    En iOS, Orbot tiene algunas limitaciones que podrían potencialmente causar fallos o fugas: iOS no tiene una función efectiva a nivel de sistema operativo para bloquear conexiones sin una VPN como Android, e iOS tiene un límite de memoria artificial para las extensiones de red que dificulta ejecutar Tor en Orbot sin fallos. Actualmente, siempre es más seguro usar Tor en un ordenador de escritorio comparado con un dispositivo móvil.

#### Snowflake

<div class="admonition recommendation" markdown>

![Logo de Snowflake](assets/images/self-contained-networks/snowflake.svg#only-light){ align=right }
![Logo de Snowflake](assets/images/self-contained-networks/snowflake-dark.svg#only-dark){ align=right }

**Snowflake** te permite donar ancho de banda al Proyecto Tor operando un «proxy Snowflake» dentro de tu navegador.

Las personas que están censuradas pueden usar proxies Snowflake para conectarse a la red Tor. Snowflake es una gran forma de contribuir a la red incluso si no tienes los conocimientos técnicos para ejecutar un relay o bridge de Tor.

[:octicons-home-16: Página principal](https://snowflake.torproject.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/snowflake/-/wikis/Technical%20Overview){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/snowflake){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://donate.torproject.org){ .card-link title="Contribuir" }

</details>

</div>

Puedes habilitar Snowflake en tu navegador abriéndolo en otra pestaña y activando el interruptor. Puedes dejarlo funcionando en segundo plano mientras navegas para contribuir con tu conexión. No recomendamos instalar Snowflake como una extensión de navegador, porque añadir extensiones de terceros puede aumentar tu superficie de ataque.

[Ejecuta Snowflake en tu navegador :material-arrow-right-drop-circle:](https://snowflake.torproject.org/embed.html){ .md-button }

Snowflake no aumenta tu privacidad de ninguna manera, ni se usa para conectarse a la red Tor dentro de tu navegador personal. Sin embargo, si tu conexión a internet no está censurada, deberías considerar ejecutarlo para ayudar a las personas en redes censuradas a lograr una mejor privacidad por sí mismas. No hay necesidad de preocuparse sobre qué sitios web está accediendo la gente a través de tu proxy —su dirección IP de navegación visible coincidirá con su nodo de salida de Tor, no con la tuya.

Ejecutar un proxy Snowflake es de bajo riesgo, incluso más que ejecutar un relay o bridge de Tor que ya no son empresas particularmente arriesgadas. Sin embargo, sigue haciendo de proxy al tráfico a través de tu red, lo que puede ser impactante de algunas formas, especialmente si tu red tiene el ancho de banda limitado. Asegúrate de entender [cómo funciona Snowflake](https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/snowflake/-/wikis/home) antes de decidir si ejecutar un proxy.

### I2P (The Invisible Internet Project)

<div class="admonition recommendation" markdown>

![Logo de I2P](assets/images/self-contained-networks/i2p.svg#only-light){ align=right }
![Logo de I2P](assets/images/self-contained-networks/i2p-dark.svg#only-dark){ align=right }

**I2P** es una capa de red que cifra tus conexiones y las enruta a través de una red de ordenadores distribuidos por todo el mundo. Está principalmente enfocada en crear una red alternativa de protección de la privacidad en lugar de hacer anónimas las conexiones normales a internet.

[:octicons-home-16: Página principal](https://geti2p.net/en){ .md-button .md-button--primary }
[:octicons-info-16:](https://geti2p.net/en/about/software){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/i2p/i2p.i2p){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://geti2p.net/en/get-involved){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=net.i2p.android)
- [:simple-android: Android](https://geti2p.net/en/download#android)
- [:fontawesome-brands-windows: Windows](https://geti2p.net/en/download#windows)
- [:simple-apple: macOS](https://geti2p.net/en/download#mac)
- [:simple-linux: Linux](https://geti2p.net/en/download#unix)

</details>

</div>

A diferencia de Tor, todo el tráfico de I2P es interno a la red I2P, lo que significa que los sitios web normales de internet **no** son directamente accesibles desde I2P. En su lugar, puedes conectarte a sitios web que están alojados anónimamente y directamente en la red I2P, que se llaman «eepsites» y tienen dominios que terminan en `.i2p`.

<div class="admonition example" markdown>
<p class="admonition-title">¡Pruébalo!</p>

Puedes probar a conectarte a *Privacy Guides* vía I2P en [privacyguides.i2p](http://privacyguides.i2p/?i2paddresshelper=fvbkmooriuqgssrjvbxu7nrwms5zyhf34r3uuppoakwwsm7ysv6q.b32.i2p).

</div>

También, a diferencia de Tor, cada nodo I2P retransmitirá tráfico para otros usuarios por defecto, en lugar de depender de voluntarios dedicados a ejecutar nodos. Hay aproximadamente [10.000](https://metrics.torproject.org/networksize.html) relays y bridges en la red Tor comparado con ~50.000 en I2P, lo que significa que hay potencialmente más formas de que tu tráfico sea enrutado para maximizar el anonimato. I2P también tiende a ser más performante que Tor, aunque esto probablemente es un efecto secundario de que Tor esté más enfocado en el tráfico normal de «clearnet» y por tanto use nodos de salida más cuello de botella. El rendimiento de los servicios ocultos generalmente se considera mucho mejor en I2P comparado con Tor. Mientras que ejecutar aplicaciones P2P como BitTorrent es desafiante en Tor (y puede impactar masivamente el rendimiento de la red Tor), es muy fácil y performante en I2P.

Hay desventajas en el enfoque de I2P, sin embargo. Que Tor dependa de nodos de salida dedicados significa que más personas en entornos menos seguros pueden usarlo, y los relays que existen en Tor probablemente sean más performantes y estables, ya que generalmente no se ejecutan en conexiones residenciales. Tor también está mucho más enfocado en la **privacidad del navegador** (es decir, anti-huella digital), con un [Navegador Tor](cap-26.md) dedicado para hacer la actividad de navegación lo más anónima posible. I2P se usa a través de tu [navegador web normal](cap-27.md), y aunque puedes configurar tu navegador para ser más protector de la privacidad, probablemente seguirás sin tener la misma huella digital de navegador que otros usuarios de I2P (no hay una «multitud» con la que mezclarse en ese sentido).

Tor probablemente sea más resistente a la censura, debido a su robusta red de puentes (bridges) y variados [transportes conectables](https://tb-manual.torproject.org/circumvention). Por otro lado, I2P usa servidores de directorio para la conexión inicial que son variados/no confiables y ejecutados por voluntarios, comparado con los codificados en duro/fiables que usa Tor que probablemente sean más fáciles de bloquear.

[^1]: El ajuste `IsolateDestAddr` se discute en la [lista de correo de Tor](https://lists.torproject.org/pipermail/tor-talk/2012-May/024403) y en la [documentación de Aislamiento de Flujo de Whonix](https://whonix.org/wiki/Stream_Isolation), donde ambos proyectos sugieren que usualmente no es un buen enfoque para la mayoría de la gente.
