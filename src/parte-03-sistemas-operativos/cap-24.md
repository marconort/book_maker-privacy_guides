---
fuente: "upstream/privacyguides.org/docs/os/ios-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de iOS"
icon: simple/apple
descripcion: iOS es un sistema operativo móvil desarrollado por Apple para el iPhone.
---

<!--
SPDX-FileCopyrightText: 2023-2026 Jonah Aragon
SPDX-FileCopyrightText: 2023-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

**iOS** y **iPadOS** son sistemas operativos móviles propietarios desarrollados por Apple para sus productos iPhone e iPad, respectivamente. Si tienes un dispositivo móvil de Apple, puedes aumentar tu privacidad desactivando algunas funciones de telemetría integradas, y endureciendo algunos ajustes de privacidad y seguridad que están incorporados en el sistema.

## Notas sobre privacidad

Los dispositivos iOS son frecuentemente elogiados por los expertos en seguridad por su robusta protección de datos y su adhesión a las mejores prácticas modernas. Sin embargo, la restrictividad del ecosistema de Apple —particularmente con sus dispositivos móviles— todavía dificulta la privacidad de varias maneras.

Generalmente consideramos que iOS proporciona mejores protecciones de privacidad y seguridad que la media para la mayoría de la gente, en comparación con los dispositivos Android de fábrica de cualquier fabricante. Sin embargo, puedes lograr estándares aún más altos de privacidad con un [sistema operativo Android personalizado](cap-23-anexo-a.md) como GrapheneOS, si quieres o necesitas ser completamente independiente de los servicios en la nube de Apple o Google.

### Bloqueo de activación

Todos los dispositivos iOS deben comprobarse contra los servidores de Bloqueo de activación de Apple cuando se configuran inicialmente o se restablecen, lo que significa que se **requiere** una conexión a internet para usar un dispositivo iOS.

### App Store obligatoria

La única fuente de aplicaciones en iOS es la App Store de Apple, que requiere una Cuenta Apple para acceder. Esto significa que Apple tiene un registro de cada aplicación que instalas en tu dispositivo, y probablemente pueda vincular esa información a tu identidad real si proporcionas a la App Store un método de pago.

### Telemetría invasiva

Apple ha tenido históricamente problemas para desasociar adecuadamente su telemetría de las Cuentas Apple en iOS. En [2019](https://theguardian.com/technology/2019/jul/26/apple-contractors-regularly-hear-confidential-details-on-siri-recordings), se descubrió que Apple transmitía grabaciones de Siri —algunas conteniendo información altamente confidencial— a sus servidores para revisión manual por contratistas de terceros. Aunque Apple detuvo temporalmente ese programa después de que esa práctica fuera [ampliamente reportada](https://theverge.com/2019/8/23/20830120/apple-contractors-siri-recordings-listening-1000-a-day-globetech-microsoft-cortana), la compañía lanzó un interruptor para [**opt out** de subir conversaciones con Siri](https://theguardian.com/technology/2019/oct/30/apple-lets-users-opt-out-of-having-siri-conversations-recorded) unos meses después en la siguiente actualización de iOS. Además, en 2021, [Apple renovó Siri](https://theguardian.com/technology/2021/jun/07/apple-overhauls-siri-to-address-privacy-concerns-and-improve-performance) para que procese las grabaciones de voz localmente en lugar de enviarlas a sus servidores.

Más recientemente, se ha descubierto que Apple transmite analíticas [incluso cuando el compartir analíticas está desactivado](https://gizmodo.com/apple-iphone-analytics-tracking-even-when-off-app-store-1849757558) en iOS, y estos datos [aparentemente](https://twitter.com/mysk_co/status/1594515229915979776) se pueden vincular fácilmente a identificadores únicos de cuentas iCloud a pesar de supuestamente estar desacoplados de las Cuentas Apple.

### Tráfico fuera de las conexiones VPN activas

La [política de privacidad de Apple respecto a las VPN](https://apple.com/legal/privacy/data/en/vpns) establece:

> Incluso cuando una VPN está activa, parte del tráfico necesario para los servicios esenciales del sistema se realizará fuera de la VPN para que tu dispositivo pueda funcionar correctamente.

## Configuración recomendada

**Nota:** Esta guía asume que estás ejecutando la última versión de iOS.

### iCloud

La mayoría de las preocupaciones de privacidad y seguridad con los productos de Apple están relacionadas con sus servicios en la nube, no con su hardware o software. Cuando usas servicios de Apple como iCloud, la mayoría de tu información se almacena en sus servidores y se asegura con claves a las que Apple tiene acceso por defecto. Puedes consultar la [documentación de Apple](https://support.apple.com/HT202303) para información sobre qué servicios están cifrados de extremo a extremo. Cualquier cosa listada como «en tránsito» o «en servidor» significa que es posible que Apple acceda a esos datos sin tu permiso. Este nivel de acceso ha sido ocasionalmente abusado por las fuerzas del orden para eludir el hecho de que tus datos están por lo demás cifrados de forma segura en tu dispositivo, y por supuesto Apple es vulnerable a filtraciones de datos como cualquier otra empresa.

Por tanto, si usas iCloud deberías [habilitar la **Protección de datos avanzada**](https://support.apple.com/HT212520). Esto cifra casi todos tus datos de iCloud con claves almacenadas en tus dispositivos (cifrado de extremo a extremo), en lugar de en los servidores de Apple, para que tus datos de iCloud estén seguros en caso de una filtración de datos, y por lo demás ocultos de Apple.

El cifrado usado por la Protección de datos avanzada, aunque robusto, [no es del todo tan robusto](https://discuss.privacyguides.net/t/apple-advances-user-security-with-powerful-new-data-protections/10778/4) como el cifrado ofrecido por otros [servicios en la nube](cap-36.md), particularmente cuando se trata de iCloud Drive. Si bien alentamos encarecidamente usar la Protección de datos avanzada si usas iCloud, también sugeriríamos considerar encontrar una alternativa a iCloud de un [proveedor de servicios más centrado en la privacidad](cap-64.md), aunque es poco probable que la mayoría de la gente se vea afectada por estas peculiaridades del cifrado.

También puedes proteger tus datos limitando lo que sincronizas con iCloud en primer lugar. En la parte superior de la aplicación **Ajustes**, verás tu nombre y foto de perfil si has iniciado sesión en iCloud. Selecciona eso, luego **iCloud**, y desactiva los interruptores de cualquier servicio que no quieras sincronizar con iCloud. Puedes ver aplicaciones de terceros listadas bajo **Mostrar todo** si se sincronizan con iCloud, que puedes desactivar aquí.

#### iCloud+

Una suscripción de pago **iCloud+** (con cualquier plan de almacenamiento de iCloud) viene con alguna funcionalidad de protección de la privacidad. Si bien esto puede proporcionar un servicio adecuado para los clientes actuales de iCloud, no recomendaríamos comprar un plan iCloud+ sobre una [VPN](cap-17-anexo.md) y un [servicio de alias de correo independiente](cap-15.md) solo por estas funciones.

[**Private Relay**](https://apple.com/legal/privacy/data/en/icloud-relay) es un servicio proxy que reenvía todo tu tráfico de Safari, tus consultas DNS y tu tráfico no cifrado en tu dispositivo a través de dos servidores: uno propiedad de Apple y otro propiedad de un proveedor externo (incluyendo Akamai, Cloudflare y Fastly). En teoría, esto debería evitar que cualquier proveedor único en la cadena —incluido Apple— tenga visibilidad completa sobre qué sitios web visitas mientras estás conectado. A diferencia de una VPN, Private Relay no protege el tráfico que ya está cifrado.

**Hide My Email** es el servicio de alias de correo de Apple. Puedes crear alias de correo de forma gratuita cuando *Inicias sesión con Apple* en un sitio web o aplicación, o generar alias ilimitados bajo demanda con un plan de pago iCloud+. Hide My Email tiene la ventaja de usar el dominio `@icloud.com` para sus alias, que puede ser menos probable que sea bloqueado en comparación con otros servicios de alias de correo, pero no ofrece funcionalidad ofrecida por servicios independientes como el cifrado automático PGP o el soporte para múltiples buzones.

#### Medios y compras

En la parte superior de la aplicación **Ajustes**, verás tu nombre y foto de perfil si has iniciado sesión en una Cuenta Apple. Selecciona eso, luego selecciona **Medios y compras** → **Ver cuenta**.

- [ ] Desactiva **Recomendaciones personalizadas**

#### Buscar mi

**Buscar mi** es un servicio que te permite rastrear tus dispositivos Apple y compartir tu ubicación con tus amigos y familia. También te permite borrar tu dispositivo remotamente en caso de que sea robado, evitando que un ladrón acceda a tus datos. Tus [datos de ubicación de Buscar mi están E2EE](https://apple.com/legal/privacy/data/en/find-my) cuando:

- Tu ubicación se comparte con un miembro de la familia o amigo, y ambos usáis iOS 17 o superior.
- Tu dispositivo está sin conexión y es localizado por la red Buscar mi.

Tus datos de ubicación no están E2EE cuando tu dispositivo está en línea y usas Buscar mi iPhone remotamente para localizar tu dispositivo. Tendrás que tomar la decisión de si estos intercambios valen la pena por los beneficios anti-robo del Bloqueo de activación.

En la parte superior de la aplicación **Ajustes**, verás tu nombre y foto de perfil si has iniciado sesión en una Cuenta Apple. Selecciona eso, luego selecciona **Buscar mi**. Aquí puedes elegir si habilitar o deshabilitar las funciones de localización de Buscar mi.

### Ajustes

Muchos otros ajustes relacionados con la privacidad se pueden encontrar en la aplicación **Ajustes**.

#### Modo avión

Activar el **Modo avión** evita que tu teléfono contacte con las torres de telefonía. Seguirás pudiendo conectarte a Wi-Fi y Bluetooth, por lo que siempre que estés conectado a Wi-Fi puedes activar este ajuste.

#### Wi-Fi

Puedes habilitar la [aleatorización de la dirección hardware](https://support.apple.com/en-us/102509#triswitch) para protegerte del rastreo a través de redes Wi-Fi, y en la misma red a lo largo del tiempo. En la red a la que estás conectado actualmente, toca el botón :material-information::

- [x] Establece **Dirección Wi-Fi privada** en **Fija** o **Rotativa**

También tienes la opción de **Limitar el rastreo de la dirección IP**. Esto es similar a iCloud Private Relay pero solo afecta a las conexiones con «rastreadores conocidos». Debido a que solo afecta a las conexiones con servidores potencialmente maliciosos, este ajuste probablemente esté bien dejarlo habilitado, pero si no quieres que *ningún* tráfico se enrute a través de los servidores de Apple, deberías desactivarlo.

#### Bluetooth

El **Bluetooth** debería desactivarse cuando no lo estés usando ya que aumenta tu superficie de ataque. Desactivar Bluetooth (o Wi-Fi) vía el Centro de control solo lo desactiva temporalmente: debes desactivarlo en Ajustes para que permanezca desactivado.

- [ ] Desactiva **Bluetooth**

Ten en cuenta que Bluetooth se activa automáticamente después de cada actualización del sistema.

#### General

El nombre de tu iPhone contendrá por defecto tu nombre de pila, y esto será visible para cualquiera en las redes a las que te conectes. Deberías cambiar esto a algo más genérico, como «iPhone». Selecciona **Información** → **Nombre** e introduce el nombre de dispositivo que prefieras.

Es importante instalar actualizaciones de software frecuentemente para obtener las últimas correcciones de seguridad. Puedes habilitar las actualizaciones automáticas para mantener tu teléfono actualizado sin tener que comprobar constantemente las actualizaciones. Selecciona **Actualización de software** → **Actualizaciones automáticas**:

- [x] Activa **Instalar automáticamente**

**AirDrop** se usa comúnmente para compartir archivos fácilmente, pero representa un riesgo significativo para la privacidad. El protocolo AirDrop difunde constantemente tu información personal a tu entorno, con protecciones de seguridad [muy débiles](https://usenix.org/system/files/sec21-heinrich.pdf). Tu identidad puede ser descubierta fácilmente por atacantes incluso con recursos limitados, y el gobierno chino ha [reconocido abiertamente](https://arstechnica.com/security/2024/01/hackers-can-id-unique-apple-airdrop-users-chinese-authorities-claim-to-do-just-that) usar tales técnicas para identificar usuarios de AirDrop en público desde 2022.

- [x] Selecciona **AirDrop** → **Recibir desactivado**

**AirPlay** te permite transmitir contenido sin problemas desde tu iPhone a un televisor; sin embargo, puede que no siempre quieras esto. Selecciona **AirPlay y Continuidad** → **AirPlay automático**:

- [x] Selecciona **Nunca** o **Preguntar**

**Actualización de apps en segundo plano** permite que tus aplicaciones actualicen su contenido mientras no las estás usando. Esto puede hacer que hagan conexiones no deseadas. Desactivar esto también puede ahorrar batería, pero puede afectar la capacidad de una aplicación para recibir información actualizada, particularmente aplicaciones de tiempo y mensajería.

Selecciona **Actualización de apps en segundo plano** y desactiva cualquier aplicación que no quieras que siga actualizándose en segundo plano. Si no quieres que ninguna aplicación se actualice en segundo plano, puedes seleccionar **Actualización de apps en segundo plano** de nuevo y desactivarla.

#### Apple Intelligence y Siri

Esto está disponible si tu dispositivo admite **[Apple Intelligence](https://support.apple.com/guide/iphone/apple-intelligence-and-privacy-iphe3f499e0e/ios)**. Apple Intelligence usa una combinación de procesamiento en el dispositivo y su **[Private Cloud Compute](https://security.apple.com/blog/private-cloud-compute)** para cosas que requieren más potencia de procesamiento de la que tu dispositivo puede proporcionar.

Para ver un informe de todas las solicitudes hechas a los servidores de Apple, puedes navegar a **Privacidad y seguridad** → **Informe de Apple Intelligence** y pulsar **Exportar actividad** para ver la actividad de los últimos 15 minutos o 7 días, dependiendo de lo que configures. Similar al **Informe de privacidad de apps** que muestra los permisos recientes accedidos por las aplicaciones en tu teléfono, el Informe de Apple Intelligence muestra igualmente lo que se está enviando a los servidores de Apple mientras usas Apple Intelligence.

Apple Intelligence puede integrarse con [ChatGPT](https://support.apple.com/guide/iphone/use-chatgpt-with-apple-intelligence-iph00fd3c8c2/ios). Si quieres la integración con ChatGPT, puedes navegar a **ChatGPT** y pulsar **Configurar**. Si quieres desactivarla, ve al mismo lugar:

- [ ] Desactiva **Usar ChatGPT**

También puedes hacer que pida confirmación cada vez si dejas la integración con ChatGPT activada:

- [x] Activa **Confirmar solicitudes**

Si no quieres que nadie pueda controlar tu teléfono con Siri cuando está bloqueado, puedes desactivar eso aquí.

- [ ] Desactiva **Permitir Siri cuando está bloqueado**

#### Face ID/Touch ID y código de acceso

Establecer una contraseña robusta en tu teléfono es el paso más importante que puedes dar para la seguridad física del dispositivo. Tendrás que hacer concesiones aquí entre seguridad y comodidad: una contraseña más larga será molesta de teclear cada vez, pero una contraseña o PIN más corto será más fácil de adivinar. Configurar Face ID o Touch ID junto con una contraseña robusta puede ser un buen compromiso entre usabilidad y seguridad.

Selecciona **Activar código** o **Cambiar código** → **Opciones de código** → **Código alfanumérico personalizado**. Asegúrate de crear una [contraseña segura](cap-07.md).

Si deseas usar Face ID o Touch ID, puedes seguir adelante y configurarlo ahora. Tu teléfono usará la contraseña que configuraste antes como respaldo en caso de que falle tu verificación biométrica. Los métodos de desbloqueo biométricos son principalmente una comodidad, aunque también evitan que las cámaras de vigilancia o la gente mirando por encima de tu hombro vean cómo introduces tu código.

Si usas biometría, deberías saber cómo desactivarla rápidamente en una emergencia. Mantener pulsado el [botón lateral](https://support.apple.com/en-us/105103) y *cualquiera* de los botones de volumen hasta que veas el deslizador «Deslizar para apagar» desactivará la biometría, requiriendo tu código para desbloquear. Tu código se requerirá después de que tu dispositivo se reinicie.

Puedes desactivar igualmente la biometría pulsando el botón lateral cinco veces, o para dispositivos con Touch ID, puedes mantener pulsado el botón lateral y nada más. Asegúrate de probar esto con anticipación, para que sepas qué método funciona para tu dispositivo.

**Protección contra dispositivos robados** añade seguridad adicional destinada a proteger tus datos personales si tu dispositivo es robado mientras está desbloqueado. Si habilitas tanto la autenticación biométrica como la función [Buscar mi](#buscar-mi) del iPhone, recomendamos habilitar esta protección:

- [x] Activa **Protección contra dispositivos robados**

Después de habilitar la Protección contra dispositivos robados, [ciertas acciones](https://support.apple.com/HT212510) requerirán autenticación biométrica sin respaldo de contraseña (en caso de que un mirón haya obtenido tu PIN), como usar el autorrelleno de contraseñas, acceder a información de pago y desactivar el Modo perdido. También añade un retraso de seguridad a ciertas acciones realizadas fuera de tu casa u otra «ubicación familiar», como requerir un temporizador de 1 hora para restablecer la contraseña de tu Cuenta Apple o cerrar sesión de tu Cuenta Apple. Este retraso está destinado a darte tiempo para habilitar el Modo perdido y asegurar tu cuenta antes de que un ladrón pueda restablecer tu dispositivo.

**Permitir acceso cuando está bloqueado** presenta opciones sobre lo que puedes permitir cuando tu teléfono está bloqueado. Elige qué funciones quieres desactivar para evitar el acceso no autorizado si alguien se hace con tu teléfono. Cuantas más de estas opciones desactives, menos podrá hacer alguien sin tu contraseña, pero menos conveniente te resultará.

Los iPhone ya son resistentes a los ataques de fuerza bruta haciéndote esperar largos períodos de tiempo después de múltiples intentos fallidos; sin embargo, ha habido históricamente exploits para eludir esto. Para estar extra seguro, puedes configurar tu teléfono para que se borre a sí mismo después de 10 intentos fallidos de código.
