---
fuente: "upstream/privacyguides.org/docs/advanced/tor-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de Tor"
icon: 'simple/torproject'
descripcion: Tor es una red descentralizada de uso gratuito diseñada para usar internet con la mayor privacidad posible.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

![Logo de Tor](../assets/images/self-contained-networks/tor.svg){ align=right }

[**Tor**](cap-35.md#tor) es una red descentralizada de uso gratuito diseñada para usar internet con la mayor privacidad posible. Si se usa adecuadamente, la red permite una navegación y comunicaciones privadas y anónimas. Debido a que el tráfico de Tor es difícil de bloquear y rastrear, Tor es una herramienta efectiva para eludir la censura.

[:material-movie-open-play-outline: Vídeo: Por qué necesitas Tor](https://www.privacyguides.org/videos/2025/03/02/why-you-need-tor){ .md-button }

Tor funciona enrutando tu tráfico de internet a través de servidores operados por voluntarios en lugar de hacer una conexión directa al sitio que estás tratando de visitar. Esto ofusca de dónde viene el tráfico, y ningún servidor en la ruta de conexión puede ver la ruta completa de de dónde viene y a dónde va el tráfico, lo que significa que incluso los servidores que estás usando para conectarte no pueden romper tu anonimato.

[:octicons-home-16:](https://torproject.org){ .card-link title="Página principal" }
[:simple-torbrowser:](http://2gzyxa5ihm7nsggfxnu52rck2vv4rvmdlkiu3zzui5du4xyclen53wid.onion){ .card-link title="Servicio Onion" }
[:octicons-info-16:](https://tb-manual.torproject.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.torproject.org/tpo/core/tor){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://donate.torproject.org){ .card-link title="Contribuir" }

## Conectarse a Tor de forma segura

Antes de conectarte a Tor, deberías considerar cuidadosamente qué esperas lograr usando Tor en primer lugar, y de quién estás tratando de ocultar tu actividad de red.

Si vives en un país libre, accedes a contenido mundano vía Tor, no te preocupa que tu ISP o los administradores de red locales tengan conocimiento de que estás usando Tor, y quieres ayudar a [desestigmatizar](https://2019.www.torproject.org/about/torusers.html.en) el uso de Tor, probablemente puedas conectarte a Tor directamente vía medios estándar como el [Navegador Tor](cap-26.md) sin preocupaciones.

Si tienes la capacidad de acceder a un proveedor de VPN de confianza y **cualquiera** de las siguientes es cierta, casi con seguridad deberías conectarte a Tor a través de una VPN:

- Ya usas un [proveedor de VPN de confianza](cap-17-anexo.md)
- Tu modelo de amenazas incluye un adversario que es capaz de extraer información de tu ISP
- Tu modelo de amenazas incluye al propio ISP como un adversario
- Tu modelo de amenazas incluye a los administradores de red locales antes que a tu ISP como un adversario

Debido a que ya [recomendamos generalmente](cap-17.md) que la gran mayoría de la gente use un proveedor de VPN de confianza por varias razones, la siguiente recomendación sobre conectarse a Tor vía una VPN probablemente te aplique a ti. <mark>No hay necesidad de desactivar tu VPN antes de conectarte a Tor</mark>, como algunos recursos en línea te harían creer.

Conectarse directamente a Tor hará que tu conexión destaque para cualquier administrador de red local o tu ISP. Detectar y correlacionar este tráfico [se ha hecho](https://edition.cnn.com/2013/12/17/justice/massachusetts-harvard-hoax) en el pasado por administradores de red para identificar y desanonimizar usuarios específicos de Tor en su red. Por otro lado, conectarse a una VPN es casi siempre menos sospechoso, porque los proveedores comerciales de VPN son usados por consumidores cotidianos para una variedad de tareas mundanas como eludir geo-restricciones, incluso en países con restricciones pesadas de internet.

Por tanto, deberías esforzarte por ocultar tu dirección IP **antes** de conectarte a la red Tor. Puedes hacer esto simplemente conectándote a una VPN (a través de un cliente instalado en tu ordenador) y luego accediendo a [Tor](cap-26.md) como de costumbre (por ejemplo, a través del Navegador Tor). Esto crea una cadena de conexión como esta:

- [x] Tú → VPN → Tor → Internet

Desde la perspectiva de tu ISP, parece que estás accediendo a una VPN normalmente (con la cobertura asociada que te proporciona). Desde la perspectiva de tu VPN, pueden ver que te estás conectando a la red Tor, pero nada sobre qué sitios web estás accediendo. Desde la perspectiva de Tor, te estás conectando normalmente, pero en el improbable caso de algún tipo de compromiso de la red Tor, solo la IP de tu VPN quedaría expuesta, y tu VPN *además* tendría que verse comprometida para desanonimizarte.

Esto **no** es un consejo de elusión de censura porque si Tor está bloqueado por completo por tu ISP, tu VPN probablemente también lo esté. Más bien, esta recomendación tiene como objetivo hacer que tu tráfico se mezcle mejor con el tráfico común de usuarios de VPN, y proporcionarte algún nivel de negación plausible ocultando el hecho de que te estás conectando a Tor a tu ISP.

---

**Desaconsejamos muy encarecidamente** combinar Tor con una VPN de ninguna otra manera. No configures tu conexión de una forma que se parezca a ninguna de las siguientes:

- Tú → Tor → VPN → Internet
- Tú → VPN → Tor → VPN → Internet
- Cualquier otra configuración

Algunos proveedores de VPN y otras publicaciones ocasionalmente recomendarán estas configuraciones **malas** para evadir prohibiciones de Tor (es decir, nodos de salida bloqueados por sitios web) en algunos lugares. [Normalmente](https://support.torproject.org/#about_change-paths), Tor cambia frecuentemente tu ruta de circuito a través de la red. Cuando eliges una VPN de *destino* permanente (conectándote a un servidor VPN *después* de Tor), estás eliminando esta ventaja y perjudicando drásticamente tu anonimato.

Configurar malas configuraciones como estas es difícil de hacer accidentalmente, porque generalmente implica configurar ajustes de proxy personalizados dentro del Navegador Tor, o configurar ajustes de proxy personalizados dentro de tu cliente VPN que enruta tu tráfico VPN a través del Navegador Tor. Mientras evites estas configuraciones no predeterminadas, probablemente estés bien.

---

<div class="admonition info" markdown>
<p class="admonition-title">Huella digital de VPN/SSH</p>

El Proyecto Tor [señala](https://gitlab.torproject.org/legacy/trac/-/wikis/doc/TorPlusVPN#vpnssh-fingerprinting) que *teóricamente* usar una VPN para ocultar las actividades de Tor de tu ISP puede no ser infalible. Se ha descubierto que las VPN son vulnerables a la huella digital del tráfico de sitios web, donde un adversario aún puede adivinar qué sitio web se está visitando porque todos los sitios web tienen patrones de tráfico específicos.

Por tanto, no es irrazonable creer que el tráfico de Tor cifrado oculto por una VPN también podría detectarse mediante métodos similares. No hay artículos de investigación sobre este tema, y seguimos considerando que los beneficios de usar una VPN superan con creces estos riesgos, pero es algo a tener en cuenta.

Si sigues creyendo que los transportes conectables (bridges) proporcionan protección adicional contra la huella digital del tráfico de sitios web que una VPN ya no proporciona, siempre tienes la opción de usar un bridge **y** una VPN junto.

</div>

Determinar si deberías usar primero una VPN para conectarte a la red Tor requerirá algo de sentido común y conocimiento de las políticas de tu propio gobierno y de tu ISP relacionadas con a qué te estás conectando. Para reiterarlo, sin embargo, estarás mejor siendo visto como si te conectaras a una red VPN comercial que directamente a la red Tor en la mayoría de los casos. Si los proveedores de VPN están censurados en tu área, entonces también puedes considerar usar transportes conectables de Tor (por ejemplo, puentes Snowflake o meek) como alternativa, pero usar estos puentes puede despertar más sospechas que los túneles estándar de WireGuard/OpenVPN.

## Lo que Tor no es

La red Tor no es la herramienta perfecta de protección de privacidad en todos los casos y tiene una serie de inconvenientes que deberían considerarse cuidadosamente. Estas cosas no deberían desanimarte de usar Tor si es apropiado para tus necesidades, pero siguen siendo cosas a tener en cuenta al decidir qué solución es más apropiada para ti.

### Tor no es una VPN gratuita

El lanzamiento de la aplicación móvil *Orbot* ha llevado a mucha gente a describir Tor como una «VPN gratuita» para todo el tráfico de tu dispositivo. Sin embargo, tratar Tor como esto plantea algunos peligros en comparación con una VPN típica.

A diferencia de los nodos de salida de Tor, los proveedores de VPN usualmente no son *activamente* [maliciosos](#informacion-relacionada-sobre-vpn). Debido a que los nodos de salida de Tor pueden ser creados por cualquiera, son puntos calientes para el registro y modificación de red. En 2020, se documentó que muchos nodos de salida de Tor degradaban el tráfico HTTPS a HTTP para [secuestrar transacciones de criptomonedas](https://therecord.media/thousands-of-tor-exit-nodes-attacked-cryptocurrency-users-over-the-past-year). También se han observado otros ataques de nodos de salida como reemplazar descargas vía canales no cifrados con malware. HTTPS mitiga estas amenazas en cierta medida.

Como ya hemos aludido, Tor también es fácilmente identificable en la red. A diferencia de un proveedor de VPN real, usar Tor te hará destacar como una persona probablemente intentando eludir a las autoridades. En un mundo perfecto, Tor sería visto por los administradores de red y las autoridades como una herramienta con muchos usos (como se ven las VPN), pero en realidad la percepción de Tor sigue siendo mucho menos legítima que la percepción de las VPN comerciales. Como tal, usar una VPN real te proporciona negación plausible, por ejemplo, «solo la usaba para ver Netflix», etc.

### El uso de Tor no es indetectable

**Incluso si usas bridges y transportes conectables,** el Proyecto Tor no proporciona ninguna herramienta para ocultar el hecho de que estás usando Tor de tu ISP. Incluso usar transportes conectables ofuscados o bridges no públicos no ocultan el hecho de que estás usando un canal de comunicaciones privado. Los transportes conectables más populares como obfs4 (que ofusca tu tráfico para «parecer nada») y meek (que usa fronting de dominio para camuflar tu tráfico) pueden ser [detectados](https://hackerfactor.com/blog/index.php?/archives/889-Tor-0day-Burning-Bridges.html) con técnicas bastante estándar de análisis de tráfico. Snowflake tiene problemas similares, y puede ser [fácilmente detectado](https://hackerfactor.com/blog/index.php?/archives/944-Tor-0day-Snowflake.html) *antes* de que incluso se establezca una conexión Tor.

Existen otros transportes conectables además de estos tres, pero típicamente dependen de la seguridad mediante oscuridad para evadir la detección. No son imposibles de detectar —simplemente son usados por tan pocas personas que no vale la pena construir detectores para ellos. No deberían confiarse si específicamente estás siendo monitorizado.

Es crítico entender la diferencia entre eludir la censura y evadir la detección. Es más fácil lograr lo primero debido a las muchas limitaciones del mundo real sobre lo que los censores de red pueden hacer realisticamente en masa, pero estas técnicas no ocultan el hecho de que tú —*específicamente* tú— estás usando Tor de una parte interesada monitorizando tu red.

### El Navegador Tor no es el navegador más *seguro*

El anonimato a menudo puede estar en conflicto con la seguridad. Tor logra el anonimato asegurando que más usuarios aparezcan [similares](https://support.torproject.org/tor-browser/features/fingerprinting-protections/#:~:text=Tor%20Browser%20is,individual%20users%20effectively.):

> El Navegador Tor está específicamente diseñado para minimizar la unicidad de la huella digital de cada usuario a través de varias métricas. Si bien es prácticamente imposible hacer que todos los usuarios del Navegador Tor sean idénticos, el objetivo es reducir el número de «cubos» distinguibles para cada métrica. Este enfoque hace más difícil rastrear a usuarios individuales de manera efectiva.

 Aunque esto es efectivo para preservar el anonimato, también crea una monocultura digital donde las mismas vulnerabilidades existen en muchas instalaciones. En ciberseguridad, las monoculturas generalmente se consideran un riesgo. La seguridad a través de la diversidad proporciona una segmentación natural al limitar el impacto de un exploit a un segmento más pequeño de usuarios. Si bien dicha diversidad es estructuralmente deseable para la seguridad, inherentemente compromete el anonimato del usuario al hacer que los individuos sean rastreables.

Además, el Navegador Tor está basado en las compilaciones de Firefox Extended Support Release, que solo recibe parches para vulnerabilidades consideradas *Críticas* y *Altas* (no *Medias* y *Bajas*). Esto significa que los atacantes podrían (por ejemplo):

1. Buscar nuevas vulnerabilidades Críticas/Altas en las compilaciones nightly o beta de Firefox, luego comprobar si son explotables en el Navegador Tor (este período de vulnerabilidad puede durar semanas).
2. Encadenar *múltiples* vulnerabilidades Medias/Bajas juntas hasta que obtienen el nivel de acceso que buscan (este período de vulnerabilidad puede durar meses o más).

Aquellos en riesgo de vulnerabilidades del navegador deberían considerar protecciones adicionales para defenderse contra exploits del Navegador Tor, como usar Whonix en [Qubes](cap-25.md) para contener tu navegación por Tor en una máquina virtual segura y proteger contra fugas.

## Construcción de rutas a servicios clearnet

Los «servicios clearnet» son sitios web a los que puedes acceder con cualquier navegador, como [privacyguides.org](https://www.privacyguides.org). Tor te permite conectarte a estos sitios web anónimamente enrutando tu tráfico a través de una red compuesta por miles de servidores ejecutados por voluntarios llamados nodos (o relays).

Cada vez que [te conectas a Tor](cap-26.md), elegirá tres nodos para construir una ruta a internet —esta ruta se llama un «circuito».

<figure markdown>
  ![Ruta de Tor mostrando tu dispositivo conectándose a un nodo de entrada, nodo medio y nodo de salida antes de llegar al sitio web de destino](../assets/images-localized/how-tor-works/tor-path.svg#only-light)
  ![Ruta de Tor mostrando tu dispositivo conectándose a un nodo de entrada, nodo medio y nodo de salida antes de llegar al sitio web de destino](../assets/images-localized/how-tor-works/tor-path-dark.svg#only-dark)
  <figcaption>Ruta del circuito Tor</figcaption>
</figure>

Cada uno de estos nodos tiene su propia función:

### El nodo de entrada

El nodo de entrada, a menudo llamado nodo guardián, es el primer nodo al que se conecta tu cliente Tor. El nodo de entrada puede ver tu dirección IP; sin embargo, no puede ver a qué te estás conectando.

A diferencia de los otros nodos, el cliente Tor seleccionará aleatoriamente un nodo de entrada y se mantendrá con él durante dos o tres meses para protegerte de ciertos ataques.[^1]

[^1]: El primer relay en tu circuito se llama un «guardián de entrada» o «guard». Es un relay rápido y estable que permanece como el primero en tu circuito durante 2-3 meses para proteger contra un ataque conocido que rompe el anonimato. El resto de tu circuito cambia con cada nuevo sitio web que visitas, y todos juntos estos relays proporcionan las protecciones completas de privacidad de Tor. Para más información sobre cómo funcionan los relays guardián, consulta esta [entrada de blog](https://blog.torproject.org/improving-tors-anonymity-changing-guard-parameters) y [documento](https://www-users.cs.umn.edu/~hoppernj/single_guard.pdf) sobre guardias de entrada. ([https://support.torproject.org/tbb/tbb-2](https://support.torproject.org/tbb/tbb-2))

### El nodo medio

El nodo medio es el segundo nodo al que se conecta tu cliente Tor. Puede ver de qué nodo vino el tráfico —el nodo de entrada— y a qué nodo va a continuación. El nodo medio no puede ver tu dirección IP ni el dominio al que te estás conectando.

Para cada nuevo circuito, el nodo medio se selecciona aleatoriamente de entre todos los nodos Tor disponibles.

### El nodo de salida

El nodo de salida es el punto en el que tu tráfico web sale de la red Tor y se reenvía a tu destino deseado. El nodo de salida no puede ver tu dirección IP, pero sí sabe a qué sitio se está conectando.

El nodo de salida se elegirá aleatoriamente de entre todos los nodos Tor disponibles ejecutados con la etiqueta de relay de salida.[^2]

[^2]: Etiqueta de relay: una (des)calificación especial de relays para posiciones de circuito (por ejemplo, «Guard», «Exit», «BadExit»), propiedades de circuito (por ejemplo, «Fast», «Stable"), o roles (por ejemplo, «Authority», «HSDir»), asignadas por las autoridades de directorio y definidas además en la especificación del protocolo de directorio. ([https://metrics.torproject.org/glossary.html](https://metrics.torproject.org/glossary.html#relay-flag))

## Construcción de rutas a servicios onion

Los «Servicios Onion» (también comúnmente referidos como «servicios ocultos») son sitios web a los que solo se puede acceder con el navegador Tor. Estos sitios web tienen un nombre de dominio largo generado aleatoriamente que termina en `.onion`.

Conectarse a un Servicio Onion en Tor funciona de forma muy similar a conectarse a un servicio clearnet, pero tu tráfico se enruta a través de un total de **seis** nodos antes de llegar al servidor de destino. Al igual que antes, sin embargo, solo tres de estos nodos contribuyen a *tu* anonimato, los otros tres nodos protegen el anonimato *del Servicio Onion*, ocultando la verdadera IP y ubicación del sitio web de la misma manera que el Navegador Tor oculta la tuya.

<figure style="width:100%" markdown>
  ![Ruta de Tor mostrando tu tráfico siendo enrutado a través de tus tres nodos Tor más tres nodos Tor adicionales que ocultan la identidad del sitio web](../assets/images-localized/how-tor-works/tor-path-hidden-service.svg#only-light)
  ![Ruta de Tor mostrando tu tráfico siendo enrutado a través de tus tres nodos Tor más tres nodos Tor adicionales que ocultan la identidad del sitio web](../assets/images-localized/how-tor-works/tor-path-hidden-service-dark.svg#only-dark)
  <figcaption>Ruta del circuito Tor con Servicios Onion. Los nodos en la <span class="pg-blue">valla azul</span> pertenecen a tu navegador, mientras que los nodos en la <span class="pg-red">valla roja</span> pertenecen al servidor, por lo que su identidad se oculta de ti.</figcaption>
</figure>

## Cifrado

Tor cifra cada paquete (un bloque de datos transmitidos) tres veces con las claves del nodo de salida, medio y de entrada en ese orden.

Una vez que Tor ha construido un circuito, la transmisión de datos se realiza de la siguiente manera:

1. Primero: Cuando el paquete llega al nodo de entrada, la primera capa de cifrado se elimina. En este paquete cifrado, el nodo de entrada encontrará otro paquete cifrado con la dirección del nodo medio. El nodo de entrada reenviará entonces el paquete al nodo medio.

2. Segundo: Cuando el nodo medio recibe el paquete del nodo de entrada, también eliminará una capa de cifrado con su clave, y esta vez encuentra un paquete cifrado con la dirección del nodo de salida. El nodo medio reenviará entonces el paquete al nodo de salida.

3. Por último: Cuando el nodo de salida recibe su paquete, eliminará la última capa de cifrado con su clave. El nodo de salida verá la dirección de destino y reenviará el paquete a esa dirección.

A continuación hay un diagrama alternativo que muestra el proceso. Cada nodo elimina su propia capa de cifrado, y cuando el servidor de destino devuelve datos, el mismo proceso ocurre enteramente en sentido inverso. Por ejemplo, el nodo de salida no sabe quién eres, pero sí sabe de qué nodo vino, y por tanto añade su propia capa de cifrado y lo envía de vuelta.

<figure markdown>
  ![Cifrado de Tor](../assets/images-localized/how-tor-works/tor-encryption.svg#only-light)
  ![Cifrado de Tor](../assets/images-localized/how-tor-works/tor-encryption-dark.svg#only-dark)
  <figcaption>Envío y recepción de datos a través de la Red Tor</figcaption>
</figure>

Tor nos permite conectarnos a un servidor sin que ninguna parte individual conozca la ruta completa. El nodo de entrada sabe quién eres, pero no a dónde vas; el nodo medio no sabe quién eres ni a dónde vas; y el nodo de salida sabe a dónde vas, pero no quién eres. Debido a que el nodo de salida es el que hace la conexión final, el servidor de destino nunca sabrá tu dirección IP.

## Advertencias

Aunque Tor proporciona garantías sólidas de privacidad, uno debe ser consciente de que Tor no es perfecto:

- Tor nunca te protege de exponerte por error, como si compartes demasiada información sobre tu identidad real.
- Los nodos de salida de Tor pueden **modificar** el tráfico no cifrado que pasa a través de ellos. Esto significa que el tráfico que no está cifrado, como el tráfico HTTP plano, puede ser cambiado por un nodo de salida malicioso. **Nunca** descargues archivos de un sitio web `http://` no cifrado a través de Tor, y asegúrate de que tu navegador está configurado para actualizar siempre el tráfico HTTP a HTTPS.
- Los nodos de salida de Tor también pueden monitorizar el tráfico que pasa a través de ellos. El tráfico no cifrado que contiene información personal identificable puede desanonimizarte ante ese nodo de salida. De nuevo, recomendamos usar solo HTTPS sobre Tor.
- Los adversarios poderosos con la capacidad de observar pasivamente *todo* el tráfico de red alrededor del globo («Adversarios Pasivos Globales») **no** son algo contra lo que Tor te proteja (y usar Tor [con una VPN](#conectarse-a-tor-de-forma-segura) no cambia este hecho).
- Los adversarios bien financiados con la capacidad de observar pasivamente *la mayoría* del tráfico de red alrededor del globo siguen teniendo una *posibilidad* de desanonimizar a los usuarios de Tor mediante análisis de tráfico avanzado.

Si deseas usar Tor para navegar por la web, solo recomendamos el **oficial** Navegador Tor —está diseñado para evitar la huella digital.

- [Navegador Tor :material-arrow-right-drop-circle:](cap-26.md#navegador-tor)

### Protecciones proporcionadas por los bridges

Los puentes (bridges) de Tor son comúnmente anunciados como un método alternativo para ocultar el uso de Tor de un ISP, en lugar de una VPN (como sugerimos usar si es posible). Algo a considerar es que aunque los bridges pueden proporcionar una elusión de censura adecuada, esto es solo un beneficio *transitorio*. No te protegen adecuadamente de que tu ISP descubra que te conectaste a Tor en el *pasado* con análisis de registros de tráfico históricos.

Para ilustrar este punto, considera el siguiente escenario: Te conectas a Tor vía un bridge, y tu ISP no lo detecta porque no está haciendo análisis sofisticado de tu tráfico, así que las cosas funcionan como se pretende. Ahora, pasan 4 meses, y la IP de tu bridge se ha hecho pública. Esta es una ocurrencia muy común con los bridges; son descubiertos y bloqueados con relativa frecuencia, simplemente no inmediatamente.

Tu ISP quiere identificar a los usuarios de Tor de hace 4 meses, y con su registro de metadatos limitado pueden ver que te conectaste a una dirección IP que más tarde se reveló que era un bridge de Tor. Prácticamente no tienes otra excusa para hacer dicha conexión, así que el ISP puede decir con muy alta confianza que eras un usuario de Tor en ese momento.

Contrasta esto con nuestro escenario recomendado, donde te conectas a Tor vía una VPN. Digamos que 4 meses después tu ISP de nuevo quiere identificar a cualquiera que usara Tor hace 4 meses. Sus registros casi con seguridad pueden identificar tu tráfico de hace 4 meses, pero todo lo que probablemente podrían ver es que te conectaste a la dirección IP de una VPN. Esto se debe a que la mayoría de los ISP solo retienen metadatos durante largos períodos de tiempo, no el contenido completo del tráfico que solicitas. Almacenar la totalidad de tus datos de tráfico requeriría una cantidad masiva de almacenamiento que casi ningún actor de amenazas poseería.

Debido a que tu ISP casi con certeza no está capturando todos los datos a nivel de paquete y almacenándolos para siempre, no tienen forma de determinar a qué te conectaste con esa VPN *después* del hecho con una técnica avanzada como la inspección profunda de paquetes, y por tanto tienes negación plausible.

Por tanto, los bridges proporcionan el mayor beneficio al eludir la censura de internet *en el momento*, pero no son un sustituto adecuado para **todos** los beneficios que usar una VPN junto con Tor puede proporcionar. De nuevo, esto no es un consejo *contra* usar bridges de Tor —solo debes ser consciente de estas limitaciones al tomar tu decisión. En algunos casos los bridges pueden ser la *única* opción (si todos los proveedores de VPN están bloqueados, por ejemplo), así que aún puedes usarlos en esas circunstancias teniendo en cuenta esta limitación.

Si crees que un bridge puede ayudar a defender contra la huella digital u otro análisis de red avanzado más de lo que un túnel VPN cifrado ya puede, siempre tienes la opción de usar un bridge junto con una VPN también. De esa manera sigues estando protegido por las técnicas de ofuscación del transporte conectable incluso si un adversario obtiene algún nivel de visibilidad en tu túnel VPN. Si decides seguir esta ruta, recomendamos conectarte a un bridge obfs4 detrás de tu VPN para una protección óptima contra la huella digital, en lugar de meek o Snowflake.

Es [posible](https://discuss.privacyguides.net/t/clarify-tors-weaknesses-with-respect-to-observability/3676/16) que el transporte conectable [WebTunnel](https://forum.torproject.org/t/tor-relays-announcement-webtunnel-a-new-pluggable-transport-for-bridges-now-available-for-deployment/8180) actualmente en prueba pueda mitigar algunas de estas preocupaciones. Seguiremos pendientes de esa tecnología a medida que se desarrolle.

## Recursos adicionales

- [Manual de usuario del Navegador Tor](https://tb-manual.torproject.org)
- [Cómo funciona Tor - Computerphile](https://youtube.com/watch?v=QRYzre4bf7I) <small>(YouTube)</small>
- [Servicios Onion de Tor - Computerphile](https://youtube.com/watch?v=lVcbq_a5N9I) <small>(YouTube)</small>
