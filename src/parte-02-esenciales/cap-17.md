---
fuente: "upstream/privacyguides.org/docs/basics/vpn-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "¿Cómo protegen tu privacidad las VPN? Nuestra visión general de las VPN"
titulo: "Visión general de las VPN"
icon: material/vpn
descripcion: Las Redes Privadas Virtuales desplazan el riesgo de tu ISP a un tercero en el que confías. Debes tener en cuenta estas cosas.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Las Redes Privadas Virtuales (VPN) son una forma de extender el final de tu red para que salga en algún otro lugar del mundo.

[:material-movie-open-play-outline: Vídeo: ¿Necesitas una VPN?](https://www.privacyguides.org/videos/2024/12/12/do-you-need-a-vpn){ .md-button }

Normalmente, un ISP puede ver el flujo de tráfico de internet que entra y sale de tu dispositivo de terminación de red (es decir, el módem). Los protocolos de cifrado como HTTPS se usan comúnmente en internet, por lo que puede que no puedan ver exactamente qué estás publicando o leyendo, pero pueden hacerse una idea de los [dominios que solicitas](../advanced/dns-overview.md#limitaciones-del-dns-cifrado).

Usar una VPN oculta incluso esta información a tu ISP, desplazando la confianza que depositas en tu red a un servidor en algún otro lugar del mundo. Como resultado, el ISP entonces solo ve que estás conectado a una VPN y nada sobre la actividad que estás pasando a través de ella.

<div class="admonition note" markdown>
<p class="admonition-title">Nota</p>

Cuando nos referimos a «Redes Privadas Virtuales» en este sitio web, normalmente nos referimos a **proveedores comerciales** de [VPN](../vpn.md), a los que pagas una cuota mensual a cambio de enrutar tu tráfico de internet de forma segura a través de sus servidores públicos. Hay muchas otras formas de VPN, como las que alojas tú mismo o las operadas por lugares de trabajo que te permiten conectarte de forma segura a recursos de red internos/de empleados; sin embargo, estas VPN suelen estar diseñadas para acceder de forma segura a redes remotas, más que para proteger la privacidad de tu conexión a internet.

</div>

## ¿Cómo funciona una VPN?

Las VPN cifran tu tráfico entre tu dispositivo y un servidor propiedad de tu proveedor de VPN. Desde la perspectiva de cualquiera entre tú y el servidor VPN, parece que te estás conectando al servidor VPN. Desde la perspectiva de cualquiera entre el servidor VPN y tu sitio de destino, todo lo que pueden ver es al servidor VPN conectándose al sitio web.

``` mermaid
flowchart LR
  763931["Tu dispositivo<div>(con cliente VPN)</div>"] ===|"Cifrado VPN"| 404512{"Servidor VPN"}
 404512 -.-|"Sin cifrado VPN"| 593753(("Internet<div>(Tu destino)</div>"))
 subgraph 763931["Tu dispositivo<div>(con cliente VPN)</div>"]
 end
```

Ten en cuenta que una VPN no añade ninguna seguridad ni cifrado a tu tráfico entre el servidor VPN y tu destino en internet. Para acceder a un sitio web de forma segura, **debes** seguir asegurándote de que se utiliza HTTPS, independientemente de si usas una VPN.

## ¿Debería usar una VPN?

**Sí**, casi con total seguridad. Las ventajas de una VPN incluyen:

1. Ocultar tu tráfico **únicamente** a tu Proveedor de Servicios de Internet.
1. Ocultar tu IP a sitios web y servicios de terceros, evitando el rastreo basado en IP.
1. Permitirte eludir las restricciones geográficas en ciertos contenidos.

Las VPN pueden proporcionar *algunos* de los mismos beneficios que proporciona Tor, como ocultar tu IP de los sitios web que visitas y desplazar geográficamente tu tráfico de red, y los buenos proveedores de VPN no cooperarán con, por ejemplo, autoridades legales de regímenes opresivos, especialmente si eliges un proveedor de VPN fuera de tu propia jurisdicción.

Las VPN no pueden cifrar los datos fuera de la conexión entre tu dispositivo y el servidor VPN. Los proveedores de VPN también pueden ver y modificar tu tráfico de la misma manera que podría hacerlo tu ISP, por lo que todavía hay un nivel de confianza que estás depositando en ellos. Y no hay forma de verificar las políticas de «no registro» de un proveedor de VPN de ninguna manera.

## ¿Cuándo no es adecuada una VPN?

Usar una VPN en casos en los que estás usando tu [identidad real o bien conocida](cap-04.md#complicado-es-mejor) en línea probablemente no sea útil. Hacerlo puede activar sistemas de detección de spam y fraude, como si fueras a iniciar sesión en el sitio web de tu banco.

Es importante recordar que una VPN no te proporcionará anonimato absoluto porque el propio proveedor de VPN seguirá teniendo acceso a tu dirección IP real, a la información del sitio web de destino y a menudo a un rastro de dinero que puede vincularse directamente contigo. Las políticas de «no registro» son meramente una promesa; si necesitas seguridad completa frente a la propia red, considera usar [Tor](../advanced/tor-overview.md) además de o en lugar de una VPN.

Tampoco deberías confiar en una VPN para asegurar tu conexión a un destino HTTP no cifrado. Para mantener privado y seguro lo que realmente haces en los sitios web que visitas, debes usar HTTPS. Esto mantendrá tus contraseñas, tokens de sesión y consultas a salvo del proveedor de VPN y otros posibles adversarios entre el servidor VPN y tu destino. Deberías activar el modo solo HTTPS en tu navegador (si lo admite) para mitigar ataques que intentan degradar tu conexión de HTTPS a HTTP.

## ¿Debería usar DNS cifrado con una VPN?

A menos que tu proveedor de VPN aloje los propios servidores DNS cifrados, **probablemente no**. Usar DOH/DOT (o cualquier otra forma de DNS cifrado) con servidores de terceros simplemente añadirá más entidades en las que confiar. Tu proveedor de VPN todavía puede ver qué sitios web visitas basándose en las direcciones IP y otros métodos. Dicho todo esto, puede haber algunas ventajas al activar el DNS cifrado para habilitar otras funciones de seguridad en tu navegador, como ECH. Las tecnologías de navegador que dependen del DNS cifrado en el navegador son relativamente nuevas y aún no están muy extendidas, por lo que si te son relevantes en particular es un ejercicio que dejamos para que investigues de forma independiente.

Otra razón común por la que se recomienda el DNS cifrado es que previene ataques de manipulación de DNS. Sin embargo, tu navegador ya debería estar comprobando los [certificados TLS](https://es.wikipedia.org/wiki/Transport_Layer_Security#Certificados_digitales) con **HTTPS** y advertirte sobre ello. Si no estás usando **HTTPS**, entonces un adversario puede seguir modificando cualquier cosa aparte de tus consultas DNS y el resultado final será poco diferente.

## ¿Debería usar Tor *y* una VPN?

Quizás. Tor no es necesariamente adecuado para todo el mundo en primer lugar. Considera tu [modelo de amenazas](cap-02.md), porque si tu adversario no es capaz de extraer información de tu proveedor de VPN, usar solo una VPN puede proporcionar suficiente protección.

Si usas Tor, entonces *probablemente* estés mejor conectándote a la red Tor a través de un proveedor comercial de VPN. Sin embargo, este es un tema complejo sobre el que hemos escrito más en nuestra página de [visión general de Tor](../advanced/tor-overview.md).

## ¿Debería acceder a Tor a través de proveedores de VPN que ofrecen «nodos Tor»?

No deberías usar esa función: la ventaja principal de usar Tor es que no confías en tu proveedor de VPN, lo cual se niega cuando usas nodos Tor alojados por tu VPN en lugar de conectarte directamente a Tor desde tu ordenador.

Actualmente, Tor solo admite el protocolo TCP. UDP (usado por [WebRTC](https://es.wikipedia.org/wiki/WebRTC), [HTTP3/QUIC](https://es.wikipedia.org/wiki/HTTP/3) y otros protocolos), [ICMP](https://es.wikipedia.org/wiki/Protocolo_de_control_de_mensajes_de_Internet) y otros paquetes serán descartados. Para compensar esto, los proveedores de VPN típicamente enrutarán todos los paquetes no-TCP a través de su servidor VPN (tu primer salto). Este es el caso de [ProtonVPN](https://protonvpn.com/support/tor-vpn). Además, al usar esta configuración de Tor sobre VPN, no tienes control sobre otras funciones importantes de Tor como [Isolated Destination Address](https://whonix.org/wiki/Stream_Isolation) (usar un circuito Tor diferente para cada dominio que visitas).

La función debería verse como una forma *cómoda* de acceder a servicios ocultos en Tor, no para mantener el anonimato. Para un anonimato adecuado, usa el [Navegador Tor](../tor.md) real.

## Propiedad comercial de las VPN

La mayoría de los servicios VPN son propiedad de las mismas [pocas empresas](https://vpnpro.com/blog/hidden-vpn-owners-unveiled-97-vpns-23-companies). Estas empresas dudosas gestionan muchos servicios VPN más pequeños para crear la ilusión de que tienes más opciones de las que realmente tienes y para maximizar beneficios. Típicamente, estos proveedores que alimentan a su empresa pantalla tienen políticas de privacidad terribles y no se les debería confiar tu tráfico de internet. Deberías ser muy estricto sobre qué proveedor decides usar.

También deberías desconfiar de que muchos sitios de reseñas de VPN son meramente vehículos publicitarios abiertos al mejor postor. ==Privacy Guides no gana dinero recomendando productos externos y nunca utiliza programas de afiliados.==

[Nuestras recomendaciones de VPN](cap-17-anexo.md){ .md-button }

## Alternativas modernas a las VPN

Recientemente, algunas organizaciones han hecho intentos de abordar algunos problemas que tienen las VPN centralizadas. Estas tecnologías son relativamente nuevas, pero vale la pena seguirles la pista a medida que el campo se desarrolla.

### Retransmisores multiparte

Los Retransmisores Multiparte (MPR) usan múltiples nodos propiedad de diferentes partes, de modo que ninguna parte individual sabe tanto quién eres como a qué te estás conectando. Esta es la idea básica detrás de Tor, pero ahora hay algunos servicios de pago que intentan emular este modelo.

Los MPR buscan resolver un problema inherente a las VPN: el hecho de que debes confiar en ellas completamente. Logran este objetivo segmentando las responsabilidades entre dos o más empresas diferentes.

Un ejemplo de un MPR disponible comercialmente es iCloud+ Private Relay de Apple, que enruta tu tráfico a través de dos servidores:

1. En primer lugar, un servidor operado por Apple.

   Este servidor puede ver la IP de tu dispositivo cuando te conectas a él, y tiene conocimiento de tu información de pago y tu Apple ID vinculada a tu suscripción de iCloud. Sin embargo, no puede ver a qué sitio web te estás conectando.

2. En segundo lugar, un servidor operado por una CDN asociada, como Cloudflare o Fastly.

   Este servidor realmente realiza la conexión a tu sitio web de destino, pero no tiene conocimiento de tu dispositivo. La única dirección IP que conoce es la del servidor de Apple.

Otros MPR gestionados por diferentes empresas operan de manera muy similar. Esta protección por segmentación solo existe si confías en que las dos empresas no coludan entre sí para desanonimizarte.

### VPN descentralizadas

Otro intento de resolver los problemas con los servicios VPN centralizados son las dVPN. Estas se basan en tecnología blockchain y afirman eliminar la confianza en una sola parte distribuyendo los nodos entre muchas personas diferentes. Sin embargo, muchas veces una dVPN utilizará por defecto un único nodo, lo que significa que necesitas confiar en ese nodo completamente, igual que en una VPN tradicional. A diferencia de una VPN tradicional, este nodo único que puede ver todo tu tráfico es una persona aleatoria en lugar de tu proveedor de VPN que puede ser auditado y tiene responsabilidades legales de cumplir su política de privacidad. Se necesita multi-salto para resolver esto, pero eso conlleva un coste de estabilidad y rendimiento.

Otra consideración es la responsabilidad legal. El nodo de salida tendrá que hacer frente a problemas legales derivados del mal uso de la red, un problema con el que la red Tor ha lidiado durante toda su existencia. Esto desanima a la gente normal de ejecutar nodos y hace que sea más atractivo para un actor malicioso con muchos recursos alojar uno. Este es un gran problema si el servicio es de un solo nodo, ya que el nodo de salida potencialmente malicioso puede ver quién eres y a qué te estás conectando.

Muchas dVPN se usan para impulsar una criptomoneda en lugar de para hacer el mejor servicio. También tienden a ser redes más pequeñas con menos nodos, haciéndolas más vulnerables a [ataques Sybil](https://es.wikipedia.org/wiki/Ataque_Sybil).

## Información relacionada sobre VPN

- [El problema de las VPN y los sitios de reseñas de privacidad](https://blog.privacyguides.org/2019/11/20/the-trouble-with-vpn-and-privacy-review-sites)
- [Investigación sobre aplicaciones VPN gratuitas](https://top10vpn.com/research/free-vpn-investigations/ownership)
- [Propietarios ocultos de VPN desvelados: 101 productos VPN gestionados por solo 23 empresas](https://vpnpro.com/blog/hidden-vpn-owners-unveiled-97-vpns-23-companies)
- [Esta empresa china está secretamente detrás de 24 aplicaciones populares que solicitan permisos peligrosos](https://vpnpro.com/blog/chinese-company-secretly-behind-popular-apps-seeking-dangerous-permissions)
- [VPN: una narrativa muy precaria](https://overengineer.dev/blog/2019/04/08/very-precarious-narrative.html) de Dennis Schubert
