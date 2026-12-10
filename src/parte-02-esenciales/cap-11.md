---
fuente: "upstream/privacyguides.org/docs/basics/hardware.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Elegir tu hardware"
icon: 'material/chip'
descripcion: El software no es lo único que importa; infórmate sobre las herramientas de hardware que usas a diario para proteger tu privacidad.
---

<!--
SPDX-FileCopyrightText: 2025-2026 Jonah Aragon
SPDX-FileCopyrightText: 2023-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Cuando se trata de debates sobre privacidad, el hardware a menudo no se tiene en cuenta tanto como el software que usamos. Tu hardware debería considerarse la base sobre la que construyes el resto de tu configuración de privacidad.

## Elegir un ordenador

Los componentes internos de tus dispositivos procesan y almacenan todos tus datos digitales. Es importante que todos los dispositivos tengan el respaldo del fabricante y los desarrolladores recibiendo continuamente actualizaciones de seguridad.

### Programas de seguridad hardware

Algunos dispositivos tendrán un «programa de seguridad hardware», que es una colaboración entre fabricantes sobre mejores prácticas y recomendaciones al diseñar el hardware, por ejemplo:

- Los [PC Windows Secured-core](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-highly-secure-11) cumplen un criterio de seguridad más alto especificado por Microsoft. Estas protecciones no solo son aplicables a los usuarios de Windows; los usuarios de otros sistemas operativos también pueden aprovechar características como la [protección DMA](https://learn.microsoft.com/en-us/windows/security/information-protection/kernel-dma-protection-for-thunderbolt) y la capacidad de desconfiar completamente de los certificados de Microsoft.
- [Android Ready SE](https://developers.google.com/android/security/android-ready-se) es una colaboración entre fabricantes para garantizar que sus dispositivos sigan las [mejores prácticas](https://source.android.com/docs/security/best-practices/hardware) e incluyan almacenamiento seguro respaldado por hardware resistente a manipulaciones para cosas como claves de cifrado.
- macOS ejecutándose en un SoC de Apple aprovecha la [seguridad hardware](cap-20.md#seguridad-hardware) que puede no estar disponible con sistemas operativos de terceros.
- La [seguridad de ChromeOS](https://chromium.org/chromium-os/developer-library/reference/security/security-whitepaper) está en su mejor momento cuando se ejecuta en un Chromebook, ya que puede hacer uso de las características de hardware disponibles como la [raíz de confianza hardware](https://chromium.org/chromium-os/developer-library/reference/security/security-whitepaper/#hardware-root-of-trust-and-verified-boot) y el arranque verificado.

Incluso si no usas estos sistemas operativos, la participación en estos programas puede indicar que el fabricante está siguiendo las mejores prácticas en lo que respecta a la seguridad hardware y las actualizaciones.

### Sistema operativo preinstalado

Los ordenadores nuevos casi siempre vienen con Windows preinstalado, a menos que compres un Mac o una máquina Linux especializada. Suele ser una buena idea borrar la unidad e instalar una copia nueva de tu sistema operativo elegido, aunque eso signifique simplemente reinstalar Windows desde cero. Debido a acuerdos entre fabricantes de hardware y proveedores de software dudosos, la instalación predeterminada de Windows a menudo viene precargada con bloatware, [adware](https://bleepingcomputer.com/news/technology/lenovo-gets-a-slap-on-the-wrist-for-superfish-adware-scandal) o incluso [malware](https://zdnet.com/article/dell-poweredge-motherboards-ship-with-malware).

### Actualizaciones de firmware

El hardware a menudo tiene problemas de seguridad que son descubiertos y parcheados a través de actualizaciones de firmware para tu hardware.

Casi cada componente de tu ordenador requiere firmware para operar, desde tu placa base hasta tus dispositivos de almacenamiento. Es ideal que todos los componentes de tu dispositivo tengan respaldo completo. Los dispositivos Apple, los Chromebooks, la mayoría de los teléfonos Android y los dispositivos Microsoft Surface manejarán las actualizaciones de firmware por ti mientras el dispositivo tenga respaldo.

Si montas tu propio PC, puede que necesites actualizar manualmente el firmware de tu placa base descargándolo del sitio web de tu OEM. Si usas Linux, considera usar la herramienta incorporada [`fwupd`](https://fwupd.org) que te permitirá comprobar y aplicar cualquier actualización de firmware disponible para tu placa base.

### TPM/Coprocesador criptográfico seguro

La mayoría de los ordenadores y teléfonos vienen equipados con un TPM (o un coprocesador criptográfico seguro similar) que almacena de forma segura tus claves de cifrado y gestiona otras funciones relacionadas con la seguridad. Si actualmente estás usando una máquina que no tiene uno de estos, podrías beneficiarte de comprar un ordenador más nuevo que tenga esta característica. Algunas placas base de escritorio y servidor tienen un «encabezado TPM» que puede aceptar una pequeña placa accesoria que contiene el TPM.

<div class="admonition Note" markdown>
<p class="admonition-title">Nota</p>

Los TPM virtuales son susceptibles a ataques de canal lateral y los TPM externos, como resultado de estar separados de la CPU en la placa base, son vulnerables a la [interceptación](https://pulsesecurity.co.nz/articles/TPM-sniffing) cuando un atacante tiene acceso al hardware. La solución a este problema es incluir el procesador seguro dentro de la propia CPU, que es el caso de los chips de Apple y el [Pluton](https://microsoft.com/en-us/security/blog/2020/11/17/meet-the-microsoft-pluton-processor-the-security-chip-designed-for-the-future-of-windows-pcs) de Microsoft.

</div>

### Biometría

Muchos dispositivos vienen equipados con un lector de huellas dactilares o capacidades de reconocimiento facial. Pueden ser muy convenientes, pero no son perfectos y a veces fallan. La mayoría de los dispositivos recurrirán a un PIN o contraseña cuando esto ocurra, lo que significa que la seguridad de tus dispositivos sigue siendo solo tan buena como tu contraseña.

La biometría puede evitar que alguien vea cómo escribes tu contraseña, por lo que si el «shoulder-surfing» (mirar por encima del hombro) forma parte de tu modelo de amenazas, la biometría es una buena opción.

La mayoría de las implementaciones de autenticación facial requieren que estés mirando tu teléfono y también solo funcionan desde una distancia relativamente cercana, por lo que no necesitas preocuparte demasiado de que alguien apunte tu teléfono a tu cara para desbloquearlo sin tu consentimiento. Aun así puedes desactivar la biometría cuando tu teléfono está bloqueado si lo deseas. En iOS, puedes mantener pulsado el botón lateral y un botón de volumen durante 3 segundos para desactivar Face ID en los modelos que lo admiten. En Android, mantén pulsado el botón de encendido y pulsa «Bloqueo» en el menú.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Algunos dispositivos no tienen el hardware adecuado para una autenticación facial segura. Hay dos tipos principales de autenticación facial: 2D y 3D. La autenticación facial 3D utiliza un proyector de puntos que permite al dispositivo crear un mapa de profundidad 3D de tu cara. Asegúrate de que tu dispositivo tenga esta capacidad.

</div>

Android define tres [clases de seguridad](https://source.android.com/docs/security/features/biometric/measure#biometric-classes) para la biometría; deberías comprobar que tu dispositivo es Clase 3 antes de activar la biometría.

### Cifrado del dispositivo

Si tu dispositivo está [cifrado](cap-44.md), tus datos están más seguros cuando tu dispositivo está completamente apagado (en lugar de simplemente en reposo), es decir, antes de que hayas introducido tu clave de cifrado o contraseña de bloqueo de pantalla por primera vez. En los teléfonos, este estado de mayor seguridad se denomina «Antes del primer desbloqueo» (BFU, Before First Unlock), y «Después del primer desbloqueo» (AFU, After First Unlock) una vez que introduces la contraseña correcta después de un reinicio/encendido. El AFU es considerablemente menos seguro contra las herramientas forenses digitales y otros exploits, en comparación con el BFU. Por tanto, si te preocupa un atacante con acceso físico a tu dispositivo, deberías apagarlo completamente siempre que no lo estés usando.

Esto puede ser poco práctico, así que considera si vale la pena, pero en cualquier caso incluso el modo AFU es efectivo contra la mayoría de las amenazas, dado que estás usando una clave de cifrado robusta.

## Hardware externo

Algunas amenazas no pueden protegerse solo con tus componentes internos. Muchas de estas opciones son altamente situacionales; por favor, evalúa si son realmente necesarias para tu modelo de amenazas.

### Claves de seguridad hardware

Las claves de hardware son dispositivos que usan criptografía robusta para autenticarte ante un dispositivo o cuenta. La idea es que, como no se pueden copiar, puedes usarlas para asegurar cuentas de tal manera que solo se pueda acceder a ellas con la posesión física de la clave, eliminando muchos ataques remotos.

[Claves de hardware recomendadas :material-arrow-right-drop-circle:](cap-10.md){ .md-button .md-button--primary } [Más información sobre claves de hardware :material-arrow-right-drop-circle:](cap-09.md#claves-de-seguridad-hardware){ .md-button }

### Cámara/Micrófono

Si no quieres confiar en los controles de permisos de tu sistema operativo para evitar que la cámara se active en primer lugar, puedes comprar bloqueadores de cámara que impidan físicamente que la luz llegue a la cámara. También podrías comprar un dispositivo que no tenga cámara integrada y usar una cámara externa que puedas desenchufar siempre que termines de usarla. Algunos dispositivos vienen con bloqueadores de cámara integrados o interruptores de hardware que desconectan físicamente la cámara de la alimentación.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Solo deberías comprar cubiertas que se ajusten a tu portátil y no causen daños al cerrar la tapa. Cubrir la cámara interferirá con las funciones de brillo automático y autenticación facial.

</div>

Para el acceso al micrófono, en la mayoría de los casos tendrás que confiar en los controles de permisos incorporados de tu sistema operativo. Alternativamente, compra un dispositivo que no tenga micrófono integrado y usa un micrófono externo que puedas desenchufar cuando termines de usarlo. Algunos dispositivos, como un [MacBook o un iPad](https://support.apple.com/guide/security/hardware-microphone-disconnect-secbbd20b00b/web), cuentan con una desconexión de hardware para el micrófono cuando cierras la tapa.

Muchos ordenadores tienen una opción en la BIOS para desactivar la cámara y el micrófono. Cuando se desactivan allí, el hardware ni siquiera aparecerá como un dispositivo en un sistema arrancado.

### Pantallas de privacidad

Las pantallas de privacidad son una película que puedes poner sobre tu pantalla normal para que la pantalla solo sea visible desde cierto ángulo. Son buenas si tu modelo de amenazas incluye a otras personas curioseando tu pantalla, pero no son infalibles, ya que cualquiera podría simplemente moverse a un ángulo de visión diferente y ver lo que hay en tu pantalla.

### Interruptores de hombre muerto

Un interruptor de hombre muerto detiene el funcionamiento de una maquinaria sin la presencia de un operador humano. Originalmente fueron diseñados como medida de seguridad, pero el mismo concepto se puede aplicar a un dispositivo electrónico para bloquearlo cuando no estás presente.

Algunos portátiles pueden [detectar](https://support.microsoft.com/en-us/windows/managing-presence-sensing-settings-in-windows-11-82285c93-440c-4e15-9081-c9e38c1290bb) cuándo estás presente y pueden bloquearse automáticamente cuando no estás sentado frente a la pantalla. Deberías comprobar la configuración de tu sistema operativo para ver si tu ordenador admite esta función.

También puedes conseguir cables, como [BusKill](https://buskill.in), que bloquearán o borrarán tu ordenador cuando el cable se desconecte.

### Anti-interdicción/Ataque de la criada malvada

La mejor manera de prevenir un ataque dirigido contra ti antes de que un dispositivo esté en tu posesión es comprarlo en una tienda física, en lugar de pedirlo a tu dirección.

Asegúrate de que tu dispositivo admita arranque seguro/verificado, y que lo tengas activado. Intenta evitar dejar tu dispositivo desatendido siempre que sea posible.

### Candados Kensington

Muchos portátiles vienen equipados con una [ranura Kensington](https://www.kensington.com/solutions/product-category/security/) que se puede usar para asegurar tu dispositivo con un **cable metálico** que se bloquea en la ranura de tu máquina. Estos candados pueden ser de combinación o con llave.

Como con todos los candados, los candados Kensington son vulnerables a [ataques físicos](https://youtu.be/vgvCxL7dMJk), por lo que deberías usarlos principalmente para disuadir el robo menor. Puedes asegurar tu portátil en casa o incluso cuando estás fuera en público usando una pata de mesa o algo que no se mueva fácilmente.

## Asegura tu red

### Compartimentación

Existen muchas soluciones que te permiten separar lo que haces en un ordenador, como las máquinas virtuales y el aislamiento (sandboxing). Sin embargo, la mejor compartimentación es la separación física. Esto es útil especialmente para situaciones en las que cierto software requiere que eludas las funciones de seguridad de tu sistema operativo, como con el software anti-trampas incluido en muchos juegos.

Para los videojuegos, puede ser útil designar una máquina como tu «máquina de juegos» y usarla solo para esa única tarea. Mantenla en una VLAN separada. Esto puede requerir el uso de un switch gestionado y un router que admita redes segregadas.

La mayoría de los routers de consumo te permiten hacer esto habilitando una «red de invitados» separada que no puede comunicarse con tu red principal. Todos los dispositivos no confiables pueden ir allí, incluidos los dispositivos IoT como tu nevera inteligente, termostato, TV, etc.

### Minimalismo

Como dice el refrán, «menos es más». Cuantos menos dispositivos tengas conectados a tu red, menor será la superficie de ataque potencial y menos trabajo te llevará asegurarte de que todos se mantengan actualizados.

Puede que te resulte útil recorrer tu casa y hacer una lista de cada dispositivo conectado que tengas para ayudarte a hacer un seguimiento.

### Routers

Tu router gestiona todo tu tráfico de red y actúa como tu primera línea de defensa entre tú y la internet abierta.

<div class="admonition Note" markdown>
<p class="admonition-title">Nota</p>

Muchos routers vienen con almacenamiento para poner tus archivos y así poder acceder a ellos desde cualquier ordenador de tu red. Recomendamos que no uses los dispositivos de red para cosas que no sean redes. En caso de que tu router se viera comprometido, tus archivos también se verían comprometidos.

</div>

Lo más importante a tener en cuenta con los routers es mantenerlos actualizados. Muchos routers modernos instalarán automáticamente las actualizaciones, pero muchos otros no lo harán. Deberías comprobar en la página de configuración de tu router esta opción. Esa página generalmente se puede acceder escribiendo `192.168.1.1` o `192.168.0.1` en la barra de URL de cualquier navegador, suponiendo que estás en la misma red. También puedes comprobar en la configuración de red de tu sistema operativo «router» o «pasarela».

Si tu router no admite actualizaciones automáticas, tendrás que ir al sitio del fabricante para descargar las actualizaciones y aplicarlas manualmente.

Muchos routers de gama de consumo no tienen respaldo durante mucho tiempo. Si tu router ya no tiene respaldo del fabricante, puedes comprobar si es compatible con [firmware FOSS](cap-60.md). También puedes comprar routers que vengan con firmware FOSS instalado por defecto; estos tienden a tener respaldo más largo que la mayoría de los routers.

Algunos ISP proporcionan un router/módem combinado. Puede ser beneficioso para la seguridad comprar un router separado y poner tu router/módem del ISP en modo solo módem. De esta manera, incluso cuando tu router proporcionado por el ISP ya no reciba actualizaciones, todavía puedes obtener actualizaciones y parches de seguridad. También significa que cualquier problema que afecte a tu módem no afectará a tu router y viceversa.
