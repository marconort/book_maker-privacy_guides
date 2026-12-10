---
fuente: "upstream/privacyguides.org/docs/os/android-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de Android"
icon: simple/android
descripcion: Android es un sistema operativo de código abierto con fuertes protecciones de seguridad, lo que lo convierte en nuestra mejor opción para teléfonos.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

![Logo de Android](../assets/images/android/android.svg){ align=right }

El **Android Open Source Project** es un sistema operativo móvil seguro que cuenta con [aislamiento de aplicaciones (sandboxing)](https://source.android.com/security/app-sandbox) robusto, [Arranque Verificado](https://source.android.com/security/verifiedboot) (AVB) y un sólido sistema de control de [permisos](https://developer.android.com/guide/topics/permissions/overview).

[:octicons-home-16:](https://source.android.com){ .card-link title="Página principal" }
[:octicons-info-16:](https://source.android.com/docs){ .card-link title="Documentación" }
[:octicons-code-16:](https://cs.android.com/android/platform/superproject/main){ .card-link title="Código fuente" }

[Nuestro consejo para Android :material-arrow-right-drop-circle:](cap-23.md){ .md-button .md-button--primary }

## Protecciones de seguridad

Los componentes clave del modelo de seguridad de Android incluyen el [arranque verificado](#arranque-verificado), las [actualizaciones de firmware](#actualizaciones-de-firmware) y un robusto [sistema de permisos](#permisos-de-android). Estas importantes características de seguridad forman la base de los criterios mínimos para nuestras recomendaciones de [teléfono móvil](cap-11-anexo.md) y [sistema operativo Android personalizado](cap-23-anexo-a.md).

### Arranque Verificado

El [**Arranque Verificado**](https://source.android.com/security/verifiedboot) es una parte importante del modelo de seguridad de Android. Según la documentación:

> El Arranque Verificado se esfuerza por garantizar que todo el código ejecutado proviene de una fuente de confianza (generalmente los OEM del dispositivo), en lugar de un atacante o corrupción. Establece una cadena completa de confianza, comenzando desde una raíz de confianza protegida por hardware hasta el bootloader, la partición de arranque y otras particiones verificadas incluyendo system, vendor y opcionalmente oem. Durante el arranque del dispositivo, cada etapa verifica la integridad y autenticidad de la siguiente etapa antes de ceder la ejecución.

Proporciona protección contra la persistencia de malware y asegura que las actualizaciones de seguridad no se puedan degradar con [protección contra rollback](https://source.android.com/security/verifiedboot/verified-boot#rollback-protection).

Android 10 y superior ha abandonado el cifrado de disco completo en favor de un [cifrado basado en archivos](https://source.android.com/security/encryption/file-based) más flexible.

El Arranque Verificado asegura la integridad de los archivos del sistema operativo, evitando así que un adversario con acceso físico manipule o instale malware en el dispositivo. En el improbable caso de que el malware pueda explotar otras partes del sistema y obtener acceso con mayores privilegios, el Arranque Verificado impedirá y revertirá los cambios en la partición del sistema al reiniciar el dispositivo.

Desafortunadamente, los OEM solo están obligados a admitir el Arranque Verificado en su distribución Android de fábrica. Solo unos pocos OEM como Google admiten la inscripción de claves AVB personalizadas en sus dispositivos. Además, algunos derivados de AOSP como LineageOS o /e/ OS no admiten el Arranque Verificado ni siquiera en hardware con soporte para Arranque Verificado para sistemas operativos de terceros. Recomendamos que compruebes el soporte **antes** de comprar un dispositivo nuevo. Los derivados de AOSP que no admiten Arranque Verificado **no** son recomendados.

Muchos OEM también tienen una implementación rota del Arranque Verificado de la que debes ser consciente más allá de su marketing. Por ejemplo, el Fairphone 3 y 4 no son seguros por defecto, ya que el [bootloader de fábrica confía en la clave pública de firma AVB](https://forum.fairphone.com/t/bootloader-avb-keys-used-in-roms-for-fairphone-3-4/83448/11). Esto rompe el arranque verificado en un dispositivo Fairphone de fábrica, ya que el sistema arrancará sistemas operativos Android alternativos (como /e/) [sin ninguna advertencia](https://source.android.com/security/verifiedboot/boot-flow#locked-devices-with-custom-root-of-trust) sobre el uso del sistema operativo personalizado.

### Actualizaciones de firmware

Las **actualizaciones de firmware** son críticas para mantener la seguridad y sin ellas tu dispositivo no puede ser seguro. Los OEM tienen acuerdos de soporte con sus socios para proporcionar los componentes de código cerrado durante un período de soporte limitado. Estos se detallan en los [Boletines de Seguridad de Android](https://source.android.com/security/bulletin) mensuales.

Como los componentes del teléfono, como el procesador y las tecnologías de radio, dependen de componentes de código cerrado, las actualizaciones deben ser proporcionadas por los respectivos fabricantes. Por tanto, es importante que compres un dispositivo dentro de un ciclo de soporte activo. [Qualcomm](https://qualcomm.com/news/releases/2020/12/qualcomm-and-google-announce-collaboration-extend-android-os-support-and) y [Samsung](https://news.samsung.com/us/samsung-galaxy-security-extending-updates-knox) admiten sus dispositivos durante 4 años, mientras que los productos más baratos a menudo tienen ciclos de soporte más cortos. Con la introducción del [Pixel 6](https://support.google.com/pixelphone/answer/4457705), Google ahora fabrica su propio SoC, y proporcionarán un mínimo de 5 años de soporte. Con la introducción de la serie Pixel 8, Google aumentó esa ventana de soporte a 7 años.

Los dispositivos en fin de vida (EOL) que ya no tienen soporte del fabricante del SoC no pueden recibir actualizaciones de firmware de los proveedores OEM o de distribuidores Android de posventa. Esto significa que los problemas de seguridad de esos dispositivos permanecerán sin corregir.

Fairphone, por ejemplo, comercializa su dispositivo Fairphone 4 como si recibiera 6 años de soporte. Sin embargo, el SoC (Qualcomm Snapdragon 750G en el Fairphone 4) tiene una fecha de fin de vida considerablemente más corta. Esto significa que las actualizaciones de seguridad de firmware de Qualcomm para el Fairphone 4 terminarán en septiembre de 2023, independientemente de si Fairphone continúa lanzando actualizaciones de seguridad de software.

### Permisos de Android

Los [**permisos en Android**](https://developer.android.com/guide/topics/permissions/overview) te otorgan control sobre qué aplicaciones pueden acceder a qué. Google regularmente realiza [mejoras](https://developer.android.com/about/versions/11/privacy/permissions) en el sistema de permisos en cada versión sucesiva. Todas las aplicaciones que instales están estrictamente [aisladas (sandboxed)](https://source.android.com/security/app-sandbox), por lo tanto, no hay necesidad de instalar ninguna aplicación antivirus.

Un smartphone con la última versión de Android siempre será más seguro que un smartphone antiguo con un antivirus de pago. Es mejor no pagar por software antivirus y ahorrar dinero para comprar un smartphone nuevo como un [Google Pixel](cap-11-anexo.md#google-pixel).

Android 10:

- El [Almacenamiento con Ámbito (Scoped Storage)](https://developer.android.com/about/versions/10/privacy/changes#scoped-storage) te da más control sobre tus archivos y puede limitar qué puede [acceder al almacenamiento externo](https://developer.android.com/training/data-storage#permissions). Las aplicaciones pueden tener un directorio específico en el almacenamiento externo, así como la capacidad de almacenar tipos específicos de medios allí.
- Acceso más restringido a la [ubicación del dispositivo](https://developer.android.com/about/versions/10/privacy/changes#app-access-device-location) introduciendo el permiso `ACCESS_BACKGROUND_LOCATION`. Esto evita que las aplicaciones accedan a la ubicación cuando se ejecutan en segundo plano sin permiso expreso del usuario.

Android 11:

- [Permisos de un solo uso](https://developer.android.com/about/versions/11/privacy/permissions#one-time) que te permiten conceder un permiso a una aplicación solo una vez.
- [Restablecimiento automático de permisos](https://developer.android.com/about/versions/11/privacy/permissions#auto-reset), que restablece los [permisos en tiempo de ejecución](https://developer.android.com/guide/topics/permissions/overview#runtime) que se concedieron cuando se abrió la aplicación.
- Permisos granulares para acceder a funciones relacionadas con el [número de teléfono](https://developer.android.com/about/versions/11/privacy/permissions#phone-numbers).

Android 12:

- Un permiso para conceder solo la [ubicación aproximada](https://developer.android.com/about/versions/12/behavior-changes-12#approximate-location).
- Restablecimiento automático de [aplicaciones hibernadas](https://developer.android.com/about/versions/12/behavior-changes-12#app-hibernation).
- [Auditoría de acceso a datos](https://developer.android.com/about/versions/12/behavior-changes-12#data-access-auditing) que facilita determinar qué parte de una aplicación está realizando un tipo específico de acceso a datos.

Android 13:

- Un permiso para el [acceso a Wi-Fi cercano](https://developer.android.com/about/versions/13/behavior-changes-13#nearby-wifi-devices-permission). Las direcciones MAC de los puntos de acceso Wi-Fi cercanos eran una forma popular para que las aplicaciones rastrearan la ubicación de un usuario.
- [Permisos de medios más granulares](https://developer.android.com/about/versions/13/behavior-changes-13#granular-media-permissions), lo que significa que puedes conceder acceso solo a imágenes, vídeos o archivos de audio.
- El uso en segundo plano de sensores ahora requiere el permiso [`BODY_SENSORS`](https://developer.android.com/about/versions/13/behavior-changes-13#body-sensors-background-permission).

Una aplicación puede solicitar un permiso para una característica específica que tiene. Por ejemplo, cualquier aplicación que pueda escanear códigos QR requerirá el permiso de cámara. Algunas aplicaciones pueden solicitar más permisos de los que necesitan.

[Exodus](https://exodus-privacy.eu.org) puede ser útil al comparar aplicaciones que tienen propósitos similares. Si una aplicación requiere muchos permisos y tiene mucha publicidad y analíticas, probablemente sea una mala señal. Recomendamos mirar los rastreadores individuales y leer sus descripciones en lugar de simplemente **contar el total** y asumir que todos los elementos listados son iguales.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Si una aplicación es principalmente un servicio basado en web, el rastreo puede ocurrir en el lado del servidor. [Facebook](https://reports.exodus-privacy.eu.org/en/reports/com.facebook.katana/latest) muestra «sin rastreadores» pero sin duda rastrea los intereses y el comportamiento de los usuarios a través del sitio. Las aplicaciones pueden evadir la detección al no usar bibliotecas de código estándar producidas por la industria publicitaria, aunque esto es poco probable.

</div>

<div class="admonition note" markdown>
<p class="admonition-title">Nota</p>

Las aplicaciones amigables con la privacidad como [Bitwarden](https://reports.exodus-privacy.eu.org/en/reports/com.x8bit.bitwarden/latest) pueden mostrar algunos rastreadores como [Google Firebase Analytics](https://reports.exodus-privacy.eu.org/en/trackers/49). Esta biblioteca incluye [Firebase Cloud Messaging](https://es.wikipedia.org/wiki/Firebase_Cloud_Messaging) que puede proporcionar [notificaciones push](https://es.wikipedia.org/wiki/Tecnolog%C3%ADa_push) en aplicaciones. [Este es el caso](https://fosstodon.org/@bitwarden/109636825700482007) de Bitwarden. Eso no significa que Bitwarden esté usando todas las funciones de analíticas que proporciona Google Firebase Analytics.

</div>

## Características de privacidad

### Perfiles de usuario

Múltiples **perfiles de usuario** se pueden encontrar en :gear: **Ajustes** → **Sistema** → **Usuarios** y son la forma más sencilla de aislar en Android.

Con los perfiles de usuario, puedes imponer restricciones en un perfil específico, como: hacer llamadas, usar SMS o instalar aplicaciones. Cada perfil está cifrado usando su propia clave de cifrado y no puede acceder a los datos de ningún otro perfil. Incluso el propietario del dispositivo no puede ver los datos de otros perfiles sin conocer su contraseña. Los múltiples perfiles de usuario son un método más seguro de aislamiento.

### Perfil de trabajo

Los [**Perfiles de trabajo**](https://support.google.com/work/android/answer/6191949) son otra forma de aislar aplicaciones individuales y pueden ser más convenientes que perfiles de usuario separados.

Se requiere una aplicación **controladora de dispositivo** como [Shelter](cap-23-anexo-b.md#shelter) para crear un Perfil de trabajo sin un MDM empresarial, a menos que estés usando un sistema operativo Android personalizado que incluya uno.

El perfil de trabajo depende de una controladora de dispositivo para funcionar. Características como *File Shuttle* y *bloqueo de búsqueda de contactos* o cualquier tipo de características de aislamiento deben ser implementadas por la controladora. También debes confiar plenamente en la aplicación controladora de dispositivo, ya que tiene acceso completo a tus datos dentro del perfil de trabajo.

Este método es generalmente menos seguro que un perfil de usuario secundario; sin embargo, sí te permite la comodidad de ejecutar aplicaciones tanto en el perfil del propietario como en el perfil de trabajo simultáneamente.

### Espacio privado

El **Espacio privado** es una función introducida en Android 15 que añade otra forma de aislar aplicaciones individuales. Puedes configurar un espacio privado en el perfil del propietario navegando a :gear: **Ajustes** → **Seguridad y privacidad** → **Espacio privado**. Una vez configurado, tu espacio privado reside en la parte inferior del cajón de aplicaciones.

Al igual que los perfiles de usuario, un espacio privado está cifrado usando su propia clave de cifrado, y tienes la opción de configurar un método de desbloqueo diferente. Al igual que los perfiles de trabajo, puedes usar aplicaciones tanto del perfil del propietario como del espacio privado simultáneamente. Las aplicaciones lanzadas desde un espacio privado se distinguen por un icono que representa una llave dentro de un escudo.

A diferencia de los perfiles de trabajo, el Espacio privado es una función nativa de Android que no requiere una aplicación de terceros para gestionarla. Por esta razón, generalmente recomendamos usar un espacio privado en lugar de un perfil de trabajo, aunque puedes usar un perfil de trabajo junto con un espacio privado.

### Kill switch de VPN

Android 7 y superior admite un kill switch de VPN, y está disponible sin necesidad de instalar aplicaciones de terceros. Esta función puede evitar fugas si la VPN se desconecta. Se puede encontrar en :gear: **Ajustes** → **Red e internet** → **VPN** → :gear: → **Bloquear conexiones sin VPN**.

### Interruptores globales

Los dispositivos Android modernos tienen interruptores globales para desactivar los servicios de Bluetooth y ubicación. Android 12 introdujo interruptores para la cámara y el micrófono. Cuando no estén en uso, recomendamos desactivar estas funciones. Las aplicaciones no pueden usar funciones desactivadas (incluso si se les conceden permisos individuales) hasta que se vuelvan a habilitar.

## Servicios de Google

Si estás usando un dispositivo con servicios de Google —ya sea con el sistema operativo de fábrica o con un sistema operativo que aísle de forma segura Google Play Services como GrapheneOS— hay una serie de cambios adicionales que puedes hacer para mejorar tu privacidad. Seguimos recomendando evitar los servicios de Google por completo, o limitar Google Play Services a un perfil de usuario/perfil de trabajo específico combinando una controladora de dispositivo como *Shelter* con el Google Play aislado de GrapheneOS.

### Programa de Protección Avanzada

Si tienes una cuenta de Google, sugerimos inscribirte en el [Programa de Protección Avanzada](https://landing.google.com/advancedprotection). Está disponible sin coste para cualquiera con dos o más claves de seguridad hardware con soporte [FIDO](cap-09.md#fido-fast-identity-online). Alternativamente, puedes usar [claves de paso (passkeys)](https://fidoalliance.org/passkeys).

El Programa de Protección Avanzada proporciona monitorización de amenazas mejorada y habilita:

- Autenticación de dos factores más estricta; por ejemplo, que [FIDO](cap-09.md#fido-fast-identity-online) **debe** usarse y no permite el uso de [SMS OTP](cap-09.md#mfa-por-sms-o-correo-electronico), [TOTP](cap-09.md#contrasena-de-un-solo-uso-basada-en-el-tiempo-totp) y [OAuth](cap-05.md#iniciar-sesion-con-oauth)
- Solo Google y aplicaciones de terceros verificadas pueden acceder a los datos de la cuenta
- Escaneo de correos entrantes en cuentas de Gmail en busca de intentos de [phishing](https://es.wikipedia.org/wiki/Phishing#Phishing_por_correo_electr%C3%B3nico)
- [Navegación segura](https://google.com/chrome/privacy/whitepaper.html#malware) más estricta con Google Chrome
- Proceso de recuperación más estricto para cuentas con credenciales perdidas

  Si usas Google Play Services no aislados (común en los sistemas operativos de fábrica), el Programa de Protección Avanzada también viene con [beneficios adicionales](https://support.google.com/accounts/answer/9764949) tales como:
- No permitir la instalación de aplicaciones fuera de Google Play Store, la tienda de aplicaciones del proveedor del sistema operativo, o vía [`adb`](https://es.wikipedia.org/wiki/Android_Debug_Bridge)
- Escaneo automático obligatorio del dispositivo con [Play Protect](https://support.google.com/googleplay/answer/2812853?#zippy=%2Chow-malware-protection-works%2Chow-privacy-alerts-work)
- Advertirte sobre aplicaciones no verificadas
- Habilitar la [Extensión de Etiquetado de Memoria (MTE)](https://developer.arm.com/documentation/108035/0100/Introduction-to-the-Memory-Tagging-Extension) basada en hardware de ARM para aplicaciones compatibles, lo que reduce la probabilidad de que ocurran exploits en el dispositivo a través de errores de corrupción de memoria

### Actualizaciones del sistema Google Play

En el pasado, las actualizaciones de seguridad de Android tenían que ser enviadas por el proveedor del sistema operativo. Android se ha vuelto más modular comenzando con Android 10, y Google puede enviar actualizaciones de seguridad para **algunos** componentes del sistema vía los privilegiados Play Services.

Si tienes un dispositivo en fin de vida enviado con Android 10 o superior y no puedes ejecutar ninguno de nuestros sistemas operativos recomendados en tu dispositivo, probablemente estarás mejor quedándote con tu instalación Android OEM (en lugar de un sistema operativo no listado aquí como LineageOS o /e/ OS). Esto te permitirá recibir **algunas** correcciones de seguridad de Google, sin violar el modelo de seguridad de Android usando un derivado inseguro de Android y aumentando tu superficie de ataque. Aún así recomendaríamos actualizar a un dispositivo con soporte tan pronto como sea posible.

### ID de publicidad

Todos los dispositivos con Google Play Services instalados generan automáticamente un [ID de publicidad](https://support.google.com/googleplay/android-developer/answer/6048248) usado para publicidad dirigida. Desactiva esta función para limitar los datos recopilados sobre ti.

En distribuciones Android con [Google Play aislado](https://grapheneos.org/usage#sandboxed-google-play), ve a :gear: **Ajustes** → **Aplicaciones** → **Sandboxed Google Play** → **Configuración de Google** → **Todos los servicios** → **Anuncios**.

- [x] Selecciona **Eliminar ID de publicidad**

En distribuciones Android con Google Play Services privilegiados (que incluye la instalación de fábrica en la mayoría de los dispositivos), la configuración puede estar en una de varias ubicaciones. Comprueba:

- :gear: **Ajustes** → **Google** → **Anuncios**
- :gear: **Ajustes** → **Privacidad** → **Anuncios**

Se te dará la opción de eliminar tu ID de publicidad o de *optar por no participar en anuncios basados en intereses* (esto varía entre las distribuciones OEM de Android). Si se te presenta la opción de eliminar el ID de publicidad, esa es la preferida. Si no, asegúrate de optar por no participar y restablecer tu ID de publicidad.

### SafetyNet y Play Integrity API

[SafetyNet](https://developer.android.com/training/safetynet/attestation) y las [Play Integrity APIs](https://developer.android.com/google/play/integrity) se usan generalmente para [aplicaciones bancarias](https://grapheneos.org/usage#banking-apps). Muchas aplicaciones bancarias funcionarán bien en GrapheneOS con servicios Play aislados, sin embargo algunas aplicaciones no financieras tienen sus propios mecanismos anti-manipulación rudimentarios que podrían fallar. GrapheneOS pasa la comprobación `basicIntegrity`, pero no la comprobación de certificación `ctsProfileMatch`. Los dispositivos con Android 8 o posterior tienen soporte de atestación hardware que no se puede eludir sin claves filtradas o vulnerabilidades graves.

En cuanto a Google Wallet, no lo recomendamos debido a su [política de privacidad](https://payments.google.com/payments/apis-secure/get_legal_document?ldo=0&ldt=privacynotice&ldl=en), que establece que debes darte de baja si no quieres que tu calificación crediticia e información personal se compartan con servicios de marketing afiliados.
