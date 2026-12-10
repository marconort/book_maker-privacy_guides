---
fuente: "upstream/privacyguides.org/docs/advanced/communication-network-types.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Tipos de redes de comunicación"
icon: 'material/transit-connection-variant'
descripcion: Una visión general de varias arquitecturas de red comúnmente usadas por las aplicaciones de mensajería instantánea.
---

<!--
SPDX-FileCopyrightText: 2019-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Hay varias arquitecturas de red comúnmente usadas para retransmitir mensajes entre personas. Estas redes pueden proporcionar diferentes garantías de privacidad, por lo que vale la pena considerar tu [modelo de amenazas](cap-02.md) al decidir qué aplicación usar.

[Mensajería instantánea recomendada](cap-32.md){ .md-button }
[:material-movie-open-play-outline: Vídeo: Es hora de dejar de usar SMS](https://www.privacyguides.org/videos/2025/01/24/its-time-to-stop-using-sms-heres-why){ .md-button }

## Redes centralizadas

![Diagrama de redes centralizadas](../assets/images/layout/network-centralized.svg){ align=left }

Los mensajeros centralizados son aquellos en los que todos los participantes están en el mismo servidor o red de servidores controlados por la misma organización.

Algunos mensajeros autoalojados te permiten configurar tu propio servidor. El autoalojamiento puede proporcionar garantías de privacidad adicionales, como no tener registros de uso o acceso limitado a los metadatos (datos sobre quién habla con quién). Los mensajeros centralizados autoalojados están aislados y todos deben estar en el mismo servidor para comunicarse.

**Ventajas:**

- Las nuevas funciones y cambios se pueden implementar más rápidamente.
- Más fácil de empezar y de encontrar contactos.
- Ecosistemas de funciones más maduros y estables, ya que son más fáciles de programar en un software centralizado.
- Los problemas de privacidad pueden reducirse cuando confías en un servidor que estás autoalojando tú mismo.

**Desventajas:**

- Puede incluir [control o acceso restringido](https://drewdevault.com/2018/08/08/Signal.html). Esto puede incluir cosas como:
- Estar [prohibido de conectar clientes de terceros](https://github.com/LibreSignal/LibreSignal/issues/37#issuecomment-217211165) a la red centralizada que podría proporcionar mayor personalización o una mejor experiencia. A menudo definido en los Términos y Condiciones de uso.
- Documentación pobre o inexistente para desarrolladores de terceros.
- La [propiedad](https://web.archive.org/web/20210729191953/https://blog.privacytools.io/delisting-wire), la política de privacidad y las operaciones del servicio pueden cambiar fácilmente cuando una sola entidad lo controla, comprometiendo potencialmente el servicio más adelante.
- El autoalojamiento requiere esfuerzo y conocimiento sobre cómo configurar un servicio.

## Redes federadas

![Diagrama de redes federadas](../assets/images/layout/network-decentralized.svg){ align=left }

Los mensajeros federados usan múltiples servidores independientes y descentralizados que pueden hablar entre sí (el correo electrónico es un ejemplo de un servicio federado). La federación permite a los administradores del sistema controlar su propio servidor y seguir siendo parte de la red de comunicaciones más grande.

Cuando se autoaloja, los miembros de un servidor federado pueden descubrir y comunicarse con miembros de otros servidores, aunque algunos servidores pueden optar por permanecer privados al no ser federados (por ejemplo, un servidor de equipo de trabajo).

**Ventajas:**

- Permite un mayor control sobre tus propios datos al ejecutar tu propio servidor.
- Te permite elegir a quién confiar tus datos eligiendo entre múltiples servidores «públicos».
- A menudo permite clientes de terceros que pueden proporcionar una experiencia más nativa, personalizada o accesible.
- El software del servidor se puede verificar que coincide con el código fuente público, asumiendo que tienes acceso al servidor, o confías en la persona que lo tiene (por ejemplo, un familiar).

**Desventajas:**

- Añadir nuevas funciones es más complejo porque estas funciones necesitan ser estandarizadas y probadas para asegurar que funcionan con todos los servidores de la red.
- Debido al punto anterior, las funciones pueden faltar, o estar incompletas o funcionar de formas inesperadas en comparación con las plataformas centralizadas, como la retransmisión de mensajes cuando estás sin conexión o la eliminación de mensajes.
- Algunos metadatos pueden estar disponibles (por ejemplo, información como «quién habla con quién», pero no el contenido real del mensaje si se usa E2EE).
- Los servidores federados generalmente requieren confiar en el administrador de tu servidor. Pueden ser un aficionado o de lo contrario no ser un «profesional de la seguridad», y pueden no servir documentos estándar como una política de privacidad o términos de servicio que detallen cómo se usan tus datos.
- Los administradores de servidores a veces eligen bloquear otros servidores, que son una fuente de abuso no moderado o rompen las reglas generales de comportamiento aceptado. Esto dificultará tu capacidad de comunicarte con miembros de esos servidores.

## Redes peer-to-peer

![Diagrama P2P](../assets/images/layout/network-distributed.svg){ align=left }

Los mensajeros P2P se conectan a una [red distribuida](https://es.wikipedia.org/wiki/Red_distribuida) de nodos para retransmitir un mensaje al destinatario sin un servidor de terceros.

Los clientes (peers) usualmente se encuentran entre sí mediante el uso de una red de [computación distribuida](https://es.wikipedia.org/wiki/Computaci%C3%B3n_distribuida). Ejemplos de esto incluyen [Tablas Hash Distribuidas](https://es.wikipedia.org/wiki/Tabla_hash_distribuida) (DHT), usadas por los [torrents](https://es.wikipedia.org/wiki/BitTorrent) e [IPFS](https://es.wikipedia.org/wiki/Sistema_de_archivos_interplanetario) por ejemplo. Otro enfoque son las redes basadas en proximidad, donde se establece una conexión vía Wi-Fi o Bluetooth (por ejemplo, Briar o el protocolo de red social [Scuttlebutt](https://scuttlebutt.nz)).

Una vez que un peer ha encontrado una ruta hacia su contacto mediante cualquiera de estos métodos, se establece una conexión directa entre ellos. Aunque los mensajes generalmente están cifrados, un observador aún puede deducir la ubicación e identidad del remitente y el destinatario.

Las redes P2P no usan servidores, ya que los peers se comunican directamente entre sí y, por tanto, no se pueden autoalojar. Sin embargo, algunos servicios adicionales pueden depender de servidores centralizados, como el descubrimiento de usuarios o la retransmisión de mensajes sin conexión, que pueden beneficiarse del autoalojamiento.

**Ventajas:**

- Se expone información mínima a terceros.
- Las plataformas P2P modernas implementan E2EE por defecto. No hay servidores que puedan potencialmente interceptar y descifrar tus transmisiones, a diferencia de los modelos centralizados y federados.

**Desventajas:**

- Conjunto de funciones reducido:
- Los mensajes solo se pueden enviar cuando ambos peers están en línea; sin embargo, tu cliente puede almacenar mensajes localmente para esperar a que el contacto vuelva a estar en línea.
- Generalmente aumenta el uso de batería en dispositivos móviles, porque el cliente debe permanecer conectado a la red distribuida para saber quién está en línea.
- Algunas funciones comunes de mensajería pueden no estar implementadas o estar incompletas, como la eliminación de mensajes.
- Tu dirección IP y la de los contactos con los que te comunicas pueden quedar expuestas si no usas el software junto con una [VPN](cap-17-anexo.md) o [Tor](cap-26.md). Muchos países tienen alguna forma de vigilancia masiva y/o retención de metadatos.

## Enrutamiento anónimo

![Diagrama de enrutamiento anónimo](../assets/images/layout/network-anonymous-routing.svg){ align=left }

Un mensajero que usa [enrutamiento anónimo](https://doi.org/10.1007/978-1-4419-5906-5_628) oculta la identidad del remitente, del destinatario, o la evidencia de que se han estado comunicando. Idealmente, un mensajero debería ocultar las tres cosas.

Hay [muchas](https://doi.org/10.1145/3182658) formas de implementar el enrutamiento anónimo. Una de las más famosas es el [onion routing](https://es.wikipedia.org/wiki/Onion_routing) (es decir, [Tor](cap-26-anexo.md)), que comunica mensajes cifrados a través de una [red superpuesta](https://es.wikipedia.org/wiki/Red_superpuesta) virtual que oculta la ubicación de cada nodo así como el destinatario y remitente de cada mensaje. El remitente y el destinatario nunca interactúan directamente y solo se encuentran a través de un nodo de encuentro secreto para que no haya filtración de direcciones IP ni ubicación física. Los nodos no pueden descifrar los mensajes, ni el destino final; solo el destinatario puede. Cada nodo intermediario solo puede descifrar una parte que indica dónde enviar el mensaje aún cifrado a continuación, hasta que llega al destinatario que puede descifrarlo completamente, de ahí las «capas de cebolla».

Autoalojar un nodo en una red de enrutamiento anónimo no proporciona al anfitrión beneficios de privacidad adicionales, sino que contribuye a la resiliencia de toda la red contra ataques de identificación en beneficio de todos.

**Ventajas:**

- Se expone información mínima o nula a otras partes.
- Los mensajes se pueden retransmitir de forma descentralizada incluso si una de las partes está sin conexión.

**Desventajas:**

- Propagación lenta de mensajes.
- A menudo limitado a menos tipos de medios, mayormente texto, ya que la red es lenta.
- Menos fiable si los nodos se seleccionan mediante enrutamiento aleatorizado; algunos nodos pueden estar muy lejos del remitente y el destinatario, añadiendo latencia o incluso fallando al transmitir mensajes si uno de los nodos se desconecta.
- Más complejo de empezar, ya que se requiere la creación y la copia de seguridad segura de una clave privada criptográfica.
- Al igual que otras plataformas descentralizadas, añadir funciones es más complejo para los desarrolladores que en una plataforma centralizada. Por tanto, las funciones pueden faltar o estar incompletamente implementadas, como la retransmisión de mensajes sin conexión o la eliminación de mensajes.
