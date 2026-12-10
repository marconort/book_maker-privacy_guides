---
fuente: "upstream/privacyguides.org/docs/real-time-communication.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Los mejores mensajeros instantáneos privados"
titulo: "Comunicación en tiempo real"
icon: material/chat-processing
descripcion: Los mensajeros cifrados como Signal y SimpleX mantienen tus comunicaciones sensibles seguras de miradas indiscretas.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2019-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }
- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-eye-outline: Vigilancia masiva](cap-03.md#programas-de-vigilancia-masiva){ .pg-blue }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Estas recomendaciones para la **comunicación cifrada en tiempo real** son excelentes para asegurar tus comunicaciones sensibles. Estos mensajeros instantáneos vienen en forma de muchos [tipos de redes de comunicación](cap-34.md).

[:material-movie-open-play-outline: Vídeo: Es hora de dejar de usar SMS](https://www.privacyguides.org/videos/2025/01/24/its-time-to-stop-using-sms-heres-why){ .md-button }

## Signal

<div class="admonition recommendation" markdown>

![Logo de Signal](assets/images/messengers/signal.svg){ align=right }

**Signal** es una aplicación móvil desarrollada por Signal Messenger LLC. La aplicación proporciona mensajería instantánea y llamadas aseguradas con el protocolo Signal, un protocolo de cifrado extremadamente seguro que admite secreto hacia adelante[^1] y seguridad post-compromiso.[^2]

[:octicons-home-16: Página principal](https://signal.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://signal.org/legal/#privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.signal.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/signalapp){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://signal.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.thoughtcrime.securesms)
- [:simple-appstore: App Store](https://apps.apple.com/app/id874139669)
- [:simple-github: GitHub](https://github.com/signalapp/Signal-Android/releases)
- [:simple-android: Android](https://signal.org/android/apk)
- [:fontawesome-brands-windows: Windows](https://signal.org/download/windows)
- [:simple-apple: macOS](https://signal.org/download/macos)
- [:simple-linux: Linux](https://signal.org/download/linux)

</details>

</div>

Signal requiere tu número de teléfono para el registro; sin embargo, deberías crear un nombre de usuario para ocultar tu número de teléfono a tus contactos:

1. En Signal, abre los ajustes de la aplicación y toca tu perfil de cuenta en la parte superior.
2. Toca **Nombre de usuario** y elige **Continuar** en la pantalla «Configura tu nombre de usuario de Signal».
3. Introduce un nombre de usuario. Tu nombre de usuario siempre irá emparejado con un conjunto único de dígitos para mantenerlo único e impedir que la gente lo adivine. Por ejemplo, si introduces «John», tu nombre de usuario podría terminar siendo `@john.35`. Por defecto, solo 2 dígitos se emparejan con tu nombre de usuario cuando lo creas, pero puedes añadir más dígitos hasta alcanzar el límite de longitud del nombre de usuario (32 caracteres).
4. Vuelve a la página principal de ajustes de la aplicación y selecciona **Privacidad**.
5. Selecciona **Número de teléfono**.
6. Cambia el ajuste **Quién puede ver mi número** a **Nadie**.
7. (Opcional) Cambia también el ajuste **Quién puede encontrarme por número** a **Nadie**, si quieres evitar que personas que ya tienen tu número de teléfono descubran tu cuenta/nombre de usuario de Signal.

Tenemos algunos consejos adicionales para configurar y endurecer tu instalación de Signal:

[Configuración y endurecimiento de Signal :material-arrow-right-drop-circle:](https://www.privacyguides.org/articles/2022/07/07/signal-configuration-and-hardening)

Las listas de contactos en Signal están cifradas usando tu PIN de Signal y el servidor no tiene acceso a ellas. Los perfiles personales también están cifrados y solo se comparten con los contactos con los que chateas.

Signal admite [grupos privados](https://signal.org/blog/signal-private-group-system), donde el servidor no tiene registro de tus membresías de grupo, títulos de grupo, avatares de grupo o atributos de grupo. Signal tiene metadatos mínimos cuando [Sealed Sender](https://signal.org/blog/sealed-sender) está habilitado. La dirección del remitente se cifra junto con el cuerpo del mensaje, y solo la dirección del destinatario es visible para el servidor. Sealed Sender solo está habilitado para personas en tu lista de contactos, pero se puede habilitar para todos los destinatarios con el mayor riesgo de recibir spam.

El protocolo fue [auditado](https://eprint.iacr.org/2016/1013.pdf) independientemente en 2016. La especificación del protocolo Signal se puede encontrar en su [documentación](https://signal.org/docs).

## SimpleX Chat

<div class="admonition recommendation" markdown>

![Logo de SimpleX Chat](assets/images/messengers/simplex.svg){ align=right }

**SimpleX Chat** es un mensajero instantáneo que no depende de ningún identificador único como números de teléfono o nombres de usuario. Su red descentralizada hace de SimpleX Chat una herramienta efectiva contra la [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }.

[:octicons-home-16: Página principal](https://simplex.chat){ .md-button .md-button--primary }
[:octicons-eye-16:](https://simplex.chat/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://simplex.chat/docs/simplex.html){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/simplex-chat){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=chat.simplex.app)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1605771084)
- [:simple-github: GitHub](https://github.com/simplex-chat/simplex-chat/releases)
- [:fontawesome-brands-windows: Windows](https://simplex.chat/downloads/#desktop-app)
- [:simple-apple: macOS](https://simplex.chat/downloads/#desktop-app)
- [:simple-linux: Linux](https://simplex.chat/downloads/#desktop-app)
- [:simple-flathub: Flathub](https://flathub.org/en/apps/chat.simplex.simplex)

</details>

</div>

SimpleX Chat proporciona mensajería directa, chats grupales y llamadas E2EE aseguradas con el [Protocolo de Mensajería SimpleX](https://github.com/simplex-chat/simplexmq/blob/stable/protocol/simplex-messaging.md), que usa cifrado de doble trinquete con resistencia cuántica. Además, SimpleX Chat proporciona protección de metadatos usando «[colas simplex](https://github.com/simplex-chat/simplexmq/blob/stable/protocol/simplex-messaging.md#simplex-queue)» unidireccionales para entregar mensajes.

Para participar en conversaciones en SimpleX Chat, debes escanear un código QR o hacer clic en un enlace de invitación. Esto te permite verificar un contacto fuera de banda, lo que protege contra ataques de intermediario (man-in-the-middle) por parte de los proveedores de red. Tus datos se pueden exportar e importar en otro dispositivo, ya que no hay servidores centrales donde se haga copia de seguridad.

Puedes encontrar una lista completa de las [características](https://github.com/simplex-chat/simplex-chat#privacy-and-security-technical-details-and-limitations) de privacidad y seguridad implementadas en SimpleX Chat en el repositorio de la aplicación.

SimpleX Chat fue auditado independientemente en [julio de 2024](https://simplex.chat/blog/20241014-simplex-network-v6-1-security-review-better-calls-user-experience.html#simplex-cryptographic-design-review-by-trail-of-bits) y en [octubre de 2022](https://simplex.chat/blog/20221108-simplex-chat-v4.2-security-audit-new-website).

## Briar

<div class="admonition recommendation" markdown>

![Logo de Briar](assets/images/messengers/briar.svg){ align=right }

**Briar** es un mensajero instantáneo cifrado que [conecta](https://briarproject.org/how-it-works) a otros clientes usando la [red Tor](cap-35.md#tor), lo que lo convierte en una herramienta efectiva para eludir la [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }. Briar también puede conectarse vía Wi-Fi o Bluetooth cuando está en proximidad local. El modo de malla local de Briar puede ser útil cuando la disponibilidad de internet es un problema.

[:octicons-home-16: Página principal](https://briarproject.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://briarproject.org/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://code.briarproject.org/briar/briar/-/wikis/home){ .card-link title="Documentación" }
[:octicons-code-16:](https://code.briarproject.org/briar/briar){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://code.briarproject.org/briar/briar#donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.briarproject.briar.android)
- [:fontawesome-brands-windows: Windows](https://briarproject.org/download-briar-desktop)
- [:simple-linux: Linux](https://briarproject.org/download-briar-desktop)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.briarproject.Briar)

</details>

</div>

Para añadir un contacto en Briar, ambos debéis añadirse primero mutuamente. Podéis intercambiar enlaces `briar://` o escanear el código QR de un contacto si estáis cerca.

Briar tiene una especificación [totalmente publicada](https://code.briarproject.org/briar/briar-spec). Briar admite secreto hacia adelante[^1] usando los protocolos [Handshake](https://code.briarproject.org/briar/briar-spec/blob/master/protocols/BHP.md) y [Transport](https://code.briarproject.org/briar/briar-spec/blob/master/protocols/BTP.md) de Bramble.

El software cliente fue [auditado](https://briarproject.org/news/2017-beta-released-security-audit) independientemente, y el protocolo de enrutamiento anónimo usa la red Tor que también ha sido auditada.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- Debe tener clientes de código abierto.
- No debe requerir compartir identificadores personales (particularmente números de teléfono o correos) con los contactos.
- Debe usar E2EE para mensajes privados por defecto.
- Debe admitir E2EE para todos los mensajes.
- Debe admitir secreto hacia adelante[^1]
- Debe tener una auditoría publicada de una tercera parte reputada e independiente.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Debería admitir secreto futuro (seguridad post-compromiso)[^2]
- Debería tener servidores de código abierto.
- Debería usar una red descentralizada, es decir, [federada o P2P](cap-34.md).
- Debería usar E2EE para todos los mensajes por defecto.
- Debería admitir Linux, macOS, Windows, Android e iOS.

[^1]: El [secreto hacia adelante](https://es.wikipedia.org/wiki/Secreto_hacia_adelante) es donde las claves se rotan muy frecuentemente, de modo que si la clave de cifrado actual se ve comprometida, no expone tampoco los mensajes **pasados**.
[^2]: El secreto futuro (o [seguridad post-compromiso](https://eprint.iacr.org/2016/221.pdf)) es una función donde se impide a un atacante descifrar mensajes **futuros** después de comprometer una clave privada, a menos que comprometan más claves de sesión en el futuro también. Esto obliga efectivamente al atacante a interceptar toda la comunicación entre las partes, ya que pierde el acceso tan pronto como ocurre un intercambio de claves que no es interceptado.
