---
fuente: "upstream/privacyguides.org/docs/os/macos-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de macOS"
icon: material/apple-finder
descripcion: macOS es el sistema operativo de escritorio de Apple que funciona con su hardware para proporcionar una seguridad robusta.
---

<!--
SPDX-FileCopyrightText: 2023-2026 Jonah Aragon
SPDX-FileCopyrightText: 2023-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

**macOS** es un sistema operativo Unix desarrollado por Apple para sus ordenadores Mac. Para mejorar la privacidad en macOS, puedes desactivar las funciones de telemetría y endurecer la configuración de privacidad y seguridad existente.

Los Mac antiguos basados en Intel y los Hackintosh no admiten todas las funciones de seguridad que ofrece macOS. Para mejorar la seguridad de los datos, recomendamos usar un Mac más reciente con [Apple Silicon](https://support.apple.com/HT211814).

## Notas sobre privacidad

Hay algunas preocupaciones notables de privacidad con macOS que deberías considerar. Estas pertenecen al propio sistema operativo, y no a las otras aplicaciones y servicios de Apple.

### Bloqueo de activación

Los dispositivos Apple Silicon nuevos se pueden configurar sin conexión a internet. Sin embargo, recuperar o restablecer tu Mac **requerirá** una conexión a internet a los servidores de Apple para comprobar contra la base de datos de Bloqueo de activación de dispositivos perdidos o robados.

### Comprobaciones de revocación de aplicaciones

macOS realiza comprobaciones en línea cuando abres una aplicación para verificar si una aplicación contiene malware conocido, y si el certificado de firma del desarrollador ha sido revocado.

Apple usa OCSP para comprobar si los certificados de firma de los desarrolladores han sido revocados. macOS admite comprobaciones OCSP cifradas y sin cifrar, pero no necesariamente identifican las aplicaciones específicas que abres. Han [publicado información](https://support.apple.com/HT202491) sobre su política de registro para este servicio. Además [prometieron](http://lapcatsoftware.com/articles/2024/8/3.html) añadir un mecanismo para que la gente pueda optar por no participar en esta comprobación en línea, pero esto no se ha añadido a macOS.

Aunque puedes [optar manualmente por no participar](https://eclecticlight.co/2021/02/23/how-to-run-apps-in-private) en esta comprobación relativamente fácilmente, recomendamos no hacerlo a menos que te vieras gravemente comprometido por las comprobaciones de revocación realizadas por macOS, porque cumplen un papel importante para garantizar que las aplicaciones comprometidas se bloqueen de ejecutarse.

## Configuración recomendada

Tu cuenta cuando configuras tu Mac por primera vez será una cuenta de Administrador, que tiene privilegios más altos que una cuenta de usuario Estándar. macOS tiene una serie de protecciones que evitan que el malware y otros programas abusen de tus privilegios de Administrador, por lo que generalmente es seguro usar esta cuenta.

Sin embargo, se han [descubierto en el pasado](https://bogner.sh/2014/03/another-mac-os-x-sudo-password-bypass) exploits en utilidades de protección como `sudo`. Si quieres evitar la posibilidad de que los programas que ejecutas abusen de tus privilegios de Administrador, podrías considerar crear una segunda cuenta de usuario Estándar que uses para las operaciones diarias. Esto tiene el beneficio adicional de hacer más obvio cuándo una aplicación necesita acceso de administrador, porque te pedirá credenciales cada vez.

Si usas una segunda cuenta, no es estrictamente necesario iniciar sesión en tu cuenta de Administrador original desde la pantalla de inicio de sesión de macOS. Cuando estés haciendo algo como usuario Estándar que requiera permisos de Administrador, el sistema debería pedirte autenticación, donde puedes introducir tus credenciales de Administrador como tu usuario Estándar de forma puntual. Apple proporciona [orientación](https://support.apple.com/HT203998) sobre cómo ocultar tu cuenta de Administrador si prefieres ver solo una única cuenta en tu pantalla de inicio de sesión.

### iCloud

Cuando usas servicios de Apple como iCloud, la mayoría de tu información se almacena en sus servidores y se asegura con claves *a las que Apple tiene acceso* por defecto. Esto se denomina [Protección de datos estándar](https://support.apple.com/en-us/102651) por Apple.

Por tanto, si usas iCloud deberías [habilitar la **Protección de datos avanzada**](https://support.apple.com/HT212520). Esto cifra casi todos tus datos de iCloud con claves almacenadas en tus dispositivos (cifrado de extremo a extremo), en lugar de en los servidores de Apple, para que tus datos de iCloud estén seguros en caso de una filtración de datos, y por lo demás ocultos de Apple.

Si quieres poder instalar aplicaciones desde la App Store pero no quieres habilitar iCloud, puedes iniciar sesión en tu Cuenta Apple desde la App Store en lugar de **Ajustes del sistema**.

### Ajustes del sistema

Hay una serie de ajustes incorporados que deberías confirmar o cambiar para endurecer tu sistema. Abre la aplicación **Ajustes**:

#### Bluetooth

- [ ] Desactiva **Bluetooth** (a menos que lo estés usando actualmente)

#### Red

Dependiendo de si estás usando **Wi-Fi** o **Ethernet** (indicado por un punto verde y la palabra «conectado»), haz clic en el icono correspondiente.

Haz clic en el botón «Detalles» junto al nombre de tu red:

- [x] Selecciona **Rotativa** en **Dirección Wi-Fi privada**

- [x] Activa **Limitar el rastreo de la dirección IP**

##### Cortafuegos

Tu cortafuegos bloquea las conexiones de red no deseadas. Cuanto más estrictos sean los ajustes de tu cortafuegos, más seguro estará tu Mac. Sin embargo, ciertos servicios quedarán bloqueados. Deberías configurar tu cortafuegos para que sea lo más estricto posible sin bloquear los servicios que usas.

- [x] Activa **Cortafuegos**

Haz clic en el botón **Opciones**:

- [x] Activa **Bloquear todas las conexiones entrantes**

Si esta configuración es demasiado estricta, puedes volver y desmarcar esto. Sin embargo, macOS típicamente te pedirá que permitas conexiones entrantes para una aplicación si la aplicación lo solicita.

#### General

Por defecto, el nombre de tu dispositivo será algo como «iMac de [tu nombre]». Debido a que este nombre se [difunde públicamente en tu red](https://support.apple.com/guide/mac-help/change-computers-local-hostname-mac-mchlp2322/26/mac/26), querrás cambiar el nombre de tu dispositivo a algo genérico como «Mac».

Haz clic en **Información** y escribe el nombre de dispositivo deseado en el campo **Nombre**.

##### Actualizaciones de software

Deberías instalar automáticamente todas las actualizaciones disponibles para asegurarte de que tu Mac tenga las últimas correcciones de seguridad.

Haz clic en el pequeño icono :material-information-outline: junto a **Actualizaciones automáticas**:

- [x] Activa **Descargar nuevas actualizaciones cuando estén disponibles**

- [x] Activa **Instalar actualizaciones de macOS**

- [x] Activa **Instalar respuestas de seguridad y archivos del sistema**

#### Apple Intelligence y Siri

Si no usas estas funciones en macOS, deberías desactivarlas:

- [ ] Desactiva **Apple Intelligence**
- [ ] Desactiva **Siri**

**[Apple Intelligence](https://apple.com/legal/privacy/data/en/intelligence-engine)** solo está disponible si tu dispositivo lo admite. Apple Intelligence usa una combinación de procesamiento en el dispositivo y su [Private Cloud Compute](https://security.apple.com/blog/private-cloud-compute) para cosas que requieren más potencia de procesamiento de la que tu dispositivo puede proporcionar.

Para ver un informe de todos los datos enviados vía Apple Intelligence, puedes navegar a **Privacidad y seguridad** → **Informe de Apple Intelligence** y pulsar **Exportar actividad** para ver la actividad de los últimos 15 minutos o 7 días, dependiendo de lo que configures. Similar al **Informe de privacidad de apps** que muestra los permisos recientes accedidos por las aplicaciones en tu teléfono, el Informe de Apple Intelligence muestra igualmente lo que se está enviando a los servidores de Apple mientras usas Apple Intelligence.

Por defecto, la integración con ChatGPT está desactivada. Si no quieres la integración con ChatGPT, puedes navegar a **ChatGPT**:

- [ ] Desactiva **Usar ChatGPT**

También puedes hacer que pida confirmación cada vez si dejas la integración con ChatGPT activada:

- [x] Activa **Confirmar solicitudes**

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Cualquier solicitud hecha con ChatGPT se enviará a los servidores de ChatGPT, no hay procesamiento en el dispositivo ni PCC como con Apple Intelligence.

</div>

#### Privacidad y seguridad

Siempre que una aplicación solicite un permiso, aparecerá aquí. Puedes decidir qué aplicaciones quieres permitir o denegar permisos específicos.

##### Servicios de localización

Puedes permitir servicios de localización por aplicación individualmente. Si no necesitas que las aplicaciones usen tu ubicación, desactivar los servicios de localización por completo es la opción más privada.

- [ ] Desactiva **Servicios de localización**

##### Análisis y mejoras

Decide si quieres compartir datos de análisis con Apple y los desarrolladores de aplicaciones.

##### Publicidad de Apple

Decide si quieres anuncios personalizados basados en tu uso.

- [ ] Desactiva **Anuncios personalizados**

##### FileVault

En los dispositivos modernos con un Secure Enclave (chip de seguridad Apple T2, Apple Silicon), tus datos siempre están cifrados, pero se descifran automáticamente mediante una clave hardware si tu dispositivo no detecta que ha sido manipulado. Habilitar [FileVault](cap-44.md#filevault) requiere además tu contraseña para descifrar tus datos, mejorando enormemente la seguridad, especialmente cuando está apagado o antes del primer inicio de sesión después de encenderlo.

En los ordenadores Mac antiguos basados en Intel, FileVault es la única forma de cifrado de disco disponible por defecto, y siempre debería habilitarse.

- [x] Haz clic en **Activar**

##### Modo de bloqueo

El **[Modo de bloqueo](https://support.apple.com/guide/mac-help/lock-mac-targeted-a-cyberattack-ibrw66f4e191/mac)** desactiva algunas funciones para mejorar la seguridad. Algunas aplicaciones o funciones no funcionarán igual que cuando está desactivado. Por ejemplo, la compilación Javascript Just-In-Time ([JIT](https://hacks.mozilla.org/2017/02/a-crash-course-in-just-in-time-jit-compilers)) y [WebAssembly](https://developer.mozilla.org/docs/WebAssembly) están desactivados en Safari con el Modo de bloqueo habilitado. Recomendamos habilitar el Modo de bloqueo y ver si impacta significativamente el uso diario.

- [x] Haz clic en **Activar**

### Aleatorización de la dirección MAC

macOS usa una dirección MAC aleatorizada cuando [realiza escaneos Wi-Fi](https://support.apple.com/guide/security/privacy-features-connecting-wireless-networks-secb9cb3140c/web) mientras está desconectado de una red.

Puedes configurar tu [dirección MAC para que sea aleatorizada](https://support.apple.com/en-us/102509) por red y rotar ocasionalmente para evitar el rastreo entre redes y en la misma red a lo largo del tiempo.

Ve a **Ajustes del sistema** → **Red** → **Wi-Fi** → **Detalles** y establece **Dirección Wi-Fi privada** en **Fija** si quieres una dirección fija pero única para la red a la que estás conectado, o **Rotativa** si quieres que cambie con el tiempo.
