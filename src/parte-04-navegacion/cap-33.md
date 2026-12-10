---
fuente: "upstream/privacyguides.org/docs/social-networks.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Redes sociales"
icon: material/account-supervisor-circle-outline
descripcion: Encuentra una nueva red social que no husmee en tus datos ni monetice tu perfil.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Estas **redes sociales** respetuosas con la privacidad te permiten participar en comunidades en línea sin dar tu información personal como tu nombre completo, número de teléfono y otros datos comúnmente solicitados por las empresas tecnológicas.

Un problema creciente entre las plataformas de redes sociales es la censura en dos formas diferentes. Primero, a menudo ceden a solicitudes de censura ilegítimas, ya sea de gobiernos maliciosos o de sus propias políticas internas. Segundo, a menudo requieren cuentas para acceder a contenido vallado que de otro modo se publicaría libremente en la internet abierta; esto censura efectivamente las actividades de navegación de los usuarios conscientes de la privacidad que no pueden pagar el coste de privacidad de abrir una cuenta en estas redes.

Las redes sociales que recomendamos resuelven el problema de la censura operando sobre un protocolo de red social abierto y descentralizado. Tampoco requieren una cuenta meramente para ver contenido disponible públicamente.

Debes tener en cuenta que **ninguna** red social es apropiada para comunicaciones privadas o sensibles. Para chatear directamente con otros, deberías usar un [mensajero instantáneo recomendado](cap-32.md) con cifrado de extremo a extremo fuerte, y usar los mensajes directos en redes sociales solo para establecer una plataforma de chat más privada y segura con tus contactos.

## Descentralización

Las redes sociales descentralizadas están construidas sobre una arquitectura que es fundamentalmente diferente a las plataformas de redes sociales convencionales, aunque bastante similar a la estructura subyacente del correo electrónico. En lugar de abrir una cuenta bajo un único servicio unificado como harías para Facebook o Discord, en su lugar eliges un servidor independiente y público al que unirte. El servidor al que te unes puede comunicarse con y descubrir otros servidores; este aspecto de la descentralización también se conoce como *federación*.

Un beneficio significativo de este modelo descentralizado es que no hay una autoridad central que pueda censurar tu cuenta a través de toda la red, aunque es posible que tu cuenta sea baneada o silenciada por un servidor individual.

Una advertencia de este modelo descentralizado es que cada servidor es su propia entidad legal, con su propia política de privacidad, términos de uso, equipo de administración y moderadores. Mientras que muchos de estos servidores son mucho *menos* restrictivos y más respetuosos con la privacidad que las plataformas de redes sociales tradicionales, algunos pueden ser mucho *más* restrictivos o potencialmente *peores* para tu privacidad. Típicamente, el software en el que se ejecuta la red social no discrimina entre estos administradores ni impone ninguna limitación a sus poderes.

## Resistencia a la censura

Aunque la censura en las redes sociales descentralizadas no existe a nivel de red, es muy posible experimentar censura a nivel de servidor dependiendo del administrador de un servidor. Los administradores tienen el poder de *defederar* de otros servidores, lo que lleva a limitar el contenido que puedes ver y las personas con las que puedes interactuar.

Si te preocupa mucho que un servidor existente censure tu contenido, el contenido disponible para ti, u otros servidores, generalmente tienes dos opciones:

1. **Alojar tú mismo el software de la red social.** Este enfoque te da exactamente la misma resistencia a la censura que cualquier otro sitio web que puedas alojar tú mismo, que es bastante alta.

2. **Usar un servicio de alojamiento gestionado.** No tenemos ninguna recomendación específica, pero hay una variedad de servicios de alojamiento que crearán un servidor nuevo en tu propio dominio (u ocasionalmente un subdominio de su dominio, pero recomendamos no hacer esto a menos que registrar tu propio dominio suponga demasiada carga para tu privacidad).

   Típicamente, los proveedores de alojamiento manejarán el lado *técnico* de tu servidor, pero dejarán completamente el lado de *moderación* en tus manos. Esto a menudo representa un mejor enfoque que el autoalojamiento para la mayoría de la gente porque puedes beneficiarte de un mayor control sobre tu propio servidor sin preocuparte por problemas técnicos o vulnerabilidades de seguridad sin parchear.

   Deberías mirar de cerca los términos de servicio y las políticas de uso aceptable de tu proveedor de alojamiento antes de registrarte. A menudo son mucho más amplios que las reglas típicas de servidores alojados, y son mucho menos propensos a aplicarse sin recurso, pero aún pueden ser restrictivos de formas indeseables.

## Mastodon

<div class="admonition recommendation" markdown>

![Logo de Mastodon](assets/images/social-networks/mastodon.svg){ align=right }

**Mastodon** es una red social basada en protocolos web abiertos y software libre y de código abierto. Usa el protocolo **:simple-activitypub: ActivityPub**, que es descentralizado como el correo electrónico: los usuarios pueden existir en diferentes servidores o incluso en diferentes plataformas pero aún así comunicarse entre sí.

[:octicons-home-16: Página principal](https://joinmastodon.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.joinmastodon.org){ .card-link title="Documentación" }

</div>

Hay muchas plataformas de software que usan ActivityPub como su protocolo de red social de backend, lo que significa que pueden hablar con servidores incluso cuando ejecutan software diferente. Por ejemplo, PeerTube es un software de publicación de vídeo que usa ActivityPub, lo que significa que puedes seguir canales en PeerTube ya sea con otra cuenta de PeerTube, *o* con una cuenta de Mastodon porque Mastodon también usa ActivityPub.

Elegimos recomendar Mastodon sobre otro software ActivityPub como tu plataforma principal de redes sociales por estas razones:

1. Mastodon tiene un sólido historial de actualizaciones de seguridad. En el puñado de circunstancias en que se han encontrado vulnerabilidades de seguridad importantes, coordinan lanzamientos de parches rápida y limpiamente. Históricamente también han hecho backport de estos parches de seguridad a ramas de características más antiguas. Esto facilita que los anfitriones de servidores menos experimentados que pueden no sentirse cómodos actualizando a los últimos lanzamientos de inmediato mantengan sus instancias seguras. Mastodon también tiene un sistema de notificación de actualizaciones incorporado en la interfaz web, haciendo mucho más probable que los administradores de servidores sean conscientes de los parches de seguridad críticos disponibles para su instancia.

2. Mastodon es en gran medida utilizable con la mayoría de los tipos de contenido. Aunque es principalmente una plataforma de microblogging, Mastodon maneja fácilmente publicaciones más largas, publicaciones de imágenes, publicaciones de vídeo, y la mayoría de las otras publicaciones que podrías encontrar al seguir usuarios de ActivityPub que no están en Mastodon. Esto hace que tu cuenta de Mastodon sea un «hub central» ideal para seguir a cualquiera independientemente de la plataforma que elijan usar. En contraste, si solo usaras una cuenta de PeerTube, *solo* podrías seguir otros canales de vídeo, por ejemplo.

3. Mastodon tiene controles de privacidad bastante completos. Tiene muchas funciones incorporadas que te permiten limitar cómo y cuándo se comparten tus datos, algunas de las cuales cubriremos a continuación. También desarrollan nuevas funciones teniendo en cuenta la privacidad. Por ejemplo, mientras que otro software ActivityPub implementó rápidamente las «publicaciones citada» meramente manejando enlaces a otras publicaciones con un modal de incrustación ligeramente diferente, Mastodon está [desarrollando](https://blog.joinmastodon.org/2025/02/bringing-quote-posts-to-mastodon) una función de publicación citada que te dará más control de grano fino cuando tu publicación sea citada.

### Elegir una instancia

Para beneficiarte al máximo de Mastodon, es crítico elegir un servidor, o «instancia», que esté bien alineado con el tipo de contenido que quieres publicar o leer. Actualmente no recomendamos ninguna instancia específica, pero puedes encontrar consejos dentro de nuestras comunidades. Recomendamos evitar *mastodon.social* y *mastodon.online* porque son operadas por la misma empresa que desarrolla Mastodon en sí. Desde la perspectiva de la descentralización, es mejor a largo plazo separar a los desarrolladores de software y a los anfitriones de servidores para que ninguna parte pueda ejercer demasiado control sobre la red en su conjunto.

### Ajustes de privacidad recomendados

Desde la interfaz web de Mastodon, haz clic en el enlace **Administración** en la barra lateral derecha. Dentro del panel de control de administración, encontrarás estas secciones en la barra lateral izquierda:

#### Perfil público

Hay una serie de controles de privacidad bajo la pestaña **privacidad y alcance** aquí. Más notablemente, presta atención a estos:

- [ ] **Aceptar automáticamente nuevos seguidores**: Deberías considerar desmarcar esta casilla para tener un perfil privado. Esto te permitirá revisar quién puede seguir tu cuenta antes de aceptarlo.

  En contraste con la mayoría de las plataformas de redes sociales, si tienes un perfil privado sigues teniendo la *opción* de publicar publicaciones que son públicamente visibles para quienes no te siguen y pueden seguir siendo impulsadas por quienes no te siguen. Por tanto, desmarcar esta casilla es la única forma de tener la *elección* de publicar ya sea a todo el mundo o a un grupo selecto de personas.

- [ ] **Mostrar seguidores y seguidos en el perfil**: Deberías desmarcar esta casilla para ocultar tu grafo social al público. Es bastante inusual que la lista de personas que sigues tenga algún beneficio genuino para otros, pero esa información puede presentar un riesgo para ti.

- [ ] **Mostrar desde qué aplicación enviaste una publicación**: Deberías desmarcar esta casilla para evitar revelar información sobre tu configuración informática personal a otros innecesariamente.

Los otros controles de privacidad en esta página deberían leerse, pero queremos souligner que **no** son controles técnicos —son meramente solicitudes que haces a otros. Por ejemplo, si eliges ocultar tu perfil de los motores de búsqueda en esta página, **nada** está realmente impidiendo que un motor de búsqueda lea tu perfil. Meramente estás solicitando que los índices de los motores de búsqueda no publiquen tu contenido a sus usuarios.

Probablemente aún desees hacer estas solicitudes porque pueden reducir prácticamente tu huella digital. Sin embargo, no deberían ser *confiables*. La única forma efectiva de ocultar tus publicaciones de los motores de búsqueda y otros es publicar con ajustes de visibilidad no públicos (solo seguidores) *y* limitar quién puede seguir tu cuenta.

#### Preferencias

Deberías cambiar tu ajuste de **privacidad de publicación** de público a: **Solo seguidores - Mostrar solo a seguidores**.

Ten en cuenta que esto solo cambia tus ajustes predeterminados para evitar sobre-compartir accidentalmente. Siempre puedes ajustar tu nivel de visibilidad al componer una nueva publicación.

#### Eliminación automática de publicaciones

- [x] Marca la casilla **Eliminar automáticamente publicaciones antiguas**.

Los ajustes predeterminados aquí están bien, y eliminarán cualquier publicación que hagas después de 2 semanas, a menos que las marques como favoritas (estrellas). Esto te da una forma fácil de controlar qué publicaciones permanecen para siempre, y cuáles son solo efímeras. Sin embargo, muchos ajustes sobre cuánto tiempo y cuándo se guardan las publicaciones se pueden ajustar aquí para adaptarse a tus propias necesidades.

Es muy raro que las publicaciones en redes sociales de más de unas pocas semanas sean leídas o relevantes para otros. Estas publicaciones antiguas a menudo se ignoran porque son difíciles de manejar en masa, pero pueden construir un perfil bastante completo sobre ti a lo largo del tiempo. Siempre deberías esforzarte por publicar contenido de forma efímera por defecto, y solo mantener las publicaciones más tiempo de forma muy intencional.

### Publicar contenido

Al publicar una nueva publicación, tendrás la opción de elegir entre estos ajustes de visibilidad:

- **Público**, que publica tu contenido a cualquiera en internet.
- **Público silencioso**, que deberías considerar equivalente a publicar públicamente. Esto no es una garantía técnica, sino meramente una solicitud que haces a otros servidores para ocultar tu publicación de algunos feeds.
- **Seguidores**, que publica tu contenido solo a tus seguidores. Si no seguiste nuestra recomendación de restringir a tus seguidores, deberías considerar esto equivalente a publicar públicamente.
- **Personas específicas**, que solo comparte la publicación con personas que están específicamente mencionadas dentro de la publicación. Esta es la versión de Mastodon de los mensajes directos, pero nunca debería confiarse para comunicaciones privadas como cubrimos antes ya que Mastodon no tiene E2EE.

Si usaste nuestros ajustes de configuración recomendados anteriores, deberías estar publicando a **Seguidores** por defecto, y solo publicando a **Público** de forma intencional y caso por caso.

## Element

<div class="admonition recommendation" markdown>

![Logo de Element](assets/images/social-networks/element.svg){ align=right }

**Element** es el cliente insignia del protocolo **:simple-matrix: [Matrix](https://matrix.org/docs/chat_basics/matrix-for-im)**, un [estándar abierto](https://spec.matrix.org/latest) que permite la comunicación descentralizada mediante salas de chat federadas. Los usuarios pueden existir en diferentes homeservers pero aún así comunicarse entre sí.

[:octicons-home-16: Página principal](https://element.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://element.io/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://element.io/help){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/element-hq){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=io.element.android.x)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1631335820)
- [:simple-github: GitHub](https://github.com/element-hq/element-x-android/releases)
- [:fontawesome-brands-windows: Windows](https://element.io/download)
- [:simple-apple: macOS](https://element.io/download)
- [:simple-linux: Linux](https://element.io/download)
- [:octicons-browser-16: Web](https://app.element.io)

</details>

</div>

### Elegir un homeserver

Para beneficiarte al máximo de Matrix, es crítico elegir un homeserver que esté bien alineado con el/los tema(s) sobre los que quieres chatear. Actualmente no recomendamos ningún homeserver específico, pero puedes encontrar consejos dentro de nuestras comunidades o recursos de terceros como [*joinmatrix.org*](https://servers.joinmatrix.org). Recomendamos evitar *matrix.org* porque son operados por la misma empresa que desarrolla Matrix en sí. Desde la perspectiva de la descentralización, es mejor a largo plazo separar a los desarrolladores de software y a los anfitriones de servidores para que ninguna parte pueda ejercer demasiado control sobre la red en su conjunto.

### Ajustes de privacidad recomendados

Desde la aplicación web o de escritorio de Element, ve a :gear: → **Todos los ajustes** para encontrar estas secciones:

#### Sesiones

Por defecto, cuando inicias sesión en Element en un nuevo dispositivo, el nombre de la sesión se poblará automáticamente con el cliente de Matrix y la plataforma que usaste para iniciar sesión. Esta información puede ser visible para otros usuarios dependiendo del cliente de Matrix que usen.

Para evitar revelar información sobre tu dispositivo personal a otros innecesariamente, considera vaciar el nombre de la sesión; esto cambiará el nombre de la sesión al ID de sesión alfanumérico generado aleatoriamente en su lugar.

#### Preferencias

- [ ] Desmarca **Enviar acuses de recibo**
- [ ] Desmarca **Enviar notificaciones de escritura**

Deberías desmarcar estas opciones para reducir la exposición de metadatos a otros usuarios al chatear en una sala pública.

#### Voz y vídeo

- [ ] Desmarca **Permitir Peer-to-Peer para llamadas 1:1**
- [ ] Desmarca **Permitir servidor de asistencia de llamada de respaldo (turn.matrix.org)**

Si decides usar Element para comunicación uno a uno, recomendamos desmarcar estos ajustes para evitar la exposición de tu dirección IP a la otra parte.

#### Seguridad y privacidad

##### Gestionar integraciones (scalar.vector.im)

Un gestor de integraciones de Matrix conecta Matrix a servicios de terceros como bots, puentes y otras mejoras. Element recopila información para proporcionar estos servicios a quienes usan un gestor de integraciones; puedes revisar su [Aviso de Privacidad](https://element.io/integration-manager-privacy-notice) detallado para la información exacta que Element recopila y las formas en que usa dicha información.

Como usuario final en un homeserver público, puedes considerar desmarcar la opción **Habilitar el gestor de integraciones**, lo que no afecta la visibilidad de bots u otros servicios de terceros. Como administrador de homeserver, considera si las partes adicionales con las que compartes tus datos valen la funcionalidad extra.

##### Sesiones

- [ ] (Opcional) Desmarca **Registrar el nombre del cliente, versión y URL para reconocer sesiones fácilmente en el gestor de sesiones**

Desmarcar esta opción puede dificultar discernir tus sesiones activas si iniciaste sesión en tu cuenta de Matrix en múltiples dispositivos.

#### Cifrado

- [x] (Opcional) Marca **En salas cifradas, enviar mensajes solo a usuarios verificados**

Con este ajuste habilitado, los usuarios no verificados (es decir, aquellos que no han usado la función **Verificar usuario**) y los dispositivos no verificados de usuarios verificados no recibirán tus mensajes en una sala con cifrado habilitado. Esto puede limitar los mensajes que puedes ver y las personas con las que puedes interactuar.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- Debe ser software libre y de código abierto.
- Debe usar un protocolo federado para comunicarse con otras instancias del software de red social.
- No debe tener restricciones no técnicas sobre con quién se puede federar.
- Debe ser utilizable dentro de un [navegador web](cap-27.md) estándar.
- Debe hacer que el contenido público sea accesible a los visitantes sin una cuenta.
- Debe permitirte limitar quién puede seguir tu perfil.
- Debe permitirte publicar contenido visible solo para tus seguidores.
- Debe admitir estándares y funciones de seguridad de aplicaciones web modernas (incluyendo [autenticación multifactor](cap-09.md)).
