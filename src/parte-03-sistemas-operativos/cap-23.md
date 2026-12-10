---
fuente: "upstream/privacyguides.org/docs/android/index.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Android"
descripcion: Nuestro consejo para reemplazar las funciones predeterminadas de Android invasivas para la privacidad con alternativas privadas y seguras.
icon: 'simple/android'
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

![Logo de Android](../assets/images/android/android.svg){ align=right }

El **Android Open Source Project** (AOSP) es un sistema operativo móvil de código abierto liderado por Google que impulsa la mayoría de los dispositivos móviles del mundo. La mayoría de los teléfonos vendidos con Android están modificados para incluir integraciones y aplicaciones invasivas como Google Play Services, por lo que puedes mejorar significativamente tu privacidad en tu dispositivo móvil reemplazando la instalación predeterminada de tu teléfono con una versión de Android sin estas características invasivas.

[Visión general de Android :material-arrow-right-drop-circle:](cap-22.md){ .md-button .md-button--primary }

## Nuestro consejo

### Reemplazar los servicios de Google

Hay muchos métodos para obtener aplicaciones en Android evitando Google Play. Siempre que sea posible, intenta usar uno de estos métodos antes de obtener tus aplicaciones de fuentes no privadas:

[Obtención de aplicaciones :material-arrow-right-drop-circle:](cap-23-anexo-c.md){ .md-button }

También hay muchas alternativas privadas a las aplicaciones que vienen preinstaladas en tu teléfono, como la aplicación de cámara. Además de las aplicaciones Android que recomendamos en todo este sitio en general, hemos creado una lista de utilidades del sistema específicas para Android que pueden resultarte útiles.

[Recomendaciones generales de aplicaciones :material-arrow-right-drop-circle:](cap-23-anexo-b.md){ .md-button }

### Instalar una distribución personalizada

Cuando compras un teléfono Android, el sistema operativo predeterminado viene con aplicaciones y funcionalidades que no forman parte del Android Open Source Project. Muchas de estas aplicaciones —incluso aplicaciones como el marcador que proporcionan funcionalidad básica del sistema— requieren integraciones invasivas con Google Play Services, que a su vez solicita privilegios para acceder a tus archivos, almacenamiento de contactos, registros de llamadas, mensajes SMS, ubicación, cámara, micrófono y otras numerosas cosas en tu dispositivo para que esas aplicaciones básicas del sistema y muchas otras aplicaciones funcionen en primer lugar. Frameworks como Google Play Services aumentan la superficie de ataque de tu dispositivo y son la fuente de varias preocupaciones de privacidad con Android.

Este problema podría resolverse usando una distribución Android alternativa, comúnmente conocida como *ROM personalizada*, que no viene con dicha integración invasiva. Desafortunadamente, muchas distribuciones Android personalizadas a menudo violan el modelo de seguridad de Android al no admitir características de seguridad críticas como AVB, protección contra rollback, actualizaciones de firmware, etc. Algunas distribuciones también envían compilaciones [`userdebug`](https://source.android.com/setup/build/building#choose-a-target) que exponen root vía [ADB](https://developer.android.com/studio/command-line/adb) y requieren políticas [más permisivas](https://github.com/LineageOS/android_system_sepolicy/search?q=userdebug&type=code) de SELinux para acomodar funciones de depuración, resultando en una superficie de ataque aún mayor y un modelo de seguridad debilitado.

Idealmente, al elegir una distribución Android personalizada, deberías asegurarte de que cumpla con el modelo de seguridad de Android. Como mínimo, la distribución debería tener compilaciones de producción, soporte para AVB, protección contra rollback, actualizaciones puntuales de firmware y del sistema operativo, y SELinux en [modo forzado](https://source.android.com/security/selinux/concepts#enforcement_levels). Todas nuestras distribuciones Android recomendadas satisfacen estos criterios:

[Distribuciones recomendadas :material-arrow-right-drop-circle:](cap-23-anexo-a.md){ .md-button }

### Evitar el root

[Hacer root](https://es.wikipedia.org/wiki/Rooting_(Android)) en teléfonos Android puede disminuir la seguridad significativamente ya que debilita el [modelo de seguridad completo de Android](https://es.wikipedia.org/wiki/Android_(sistema_operativo)#Seguridad_y_privacidad). Esto puede disminuir la privacidad si hay un exploit que se vea asistido por la seguridad disminuida. Los métodos comunes de root implican manipular directamente la partición de arranque, haciendo imposible realizar un Arranque Verificado exitoso. Las aplicaciones que requieren root también modificarán la partición del sistema, lo que significa que el Arranque Verificado tendría que permanecer desactivado. Tener root expuesto directamente en la interfaz de usuario también aumenta la superficie de ataque de tu dispositivo y puede ayudar en vulnerabilidades de [escalada de privilegios](https://es.wikipedia.org/wiki/Escalada_de_privilegios) y sorteos de políticas SELinux.

Los bloqueadores de contenido que modifican el [archivo hosts](https://es.wikipedia.org/wiki/Archivo_hosts) (como AdAway) y los cortafuegos que requieren acceso root persistente (como AFWall+) son peligrosos y no deberían usarse. Tampoco son la forma correcta de resolver sus propósitos previstos. Para el bloqueo de contenido, sugerimos [DNS cifrado](cap-31.md) o la funcionalidad de bloqueo de contenido proporcionada por una VPN en su lugar. TrackerControl y AdAway en modo sin root ocuparán el espacio de la VPN (usando una VPN local de bucle invertido), impidiéndote usar servicios de mejora de la privacidad como [Orbot](cap-35.md#orbot) o un [proveedor de VPN real](cap-17-anexo.md).

AFWall+ funciona basándose en el enfoque de [filtrado de paquetes](https://es.wikipedia.org/wiki/Cortafuegos_(inform%C3%A1tica)#Filtrado_de_paquetes) y puede ser sorteable en algunas situaciones.

No creemos que los sacrificios de seguridad hechos al hacer root en un teléfono valgan la pena por los cuestionables beneficios de privacidad de esas aplicaciones.

### Instalar actualizaciones regularmente

Es importante no usar una versión de Android en [fin de vida](https://endoflife.date/android). Las versiones más nuevas de Android reciben no solo actualizaciones de seguridad para el sistema operativo sino también importantes actualizaciones de mejora de la privacidad.

Por ejemplo, [antes de Android 10](https://developer.android.com/about/versions/10/privacy/changes) cualquier aplicación con el permiso [`READ_PHONE_STATE`](https://developer.android.com/reference/android/Manifest.permission#READ_PHONE_STATE) podía acceder a números de serie sensibles y únicos de tu teléfono como [IMEI](https://es.wikipedia.org/wiki/Identidad_internacional_de_equipo_m%C3%B3vil), [MEID](https://es.wikipedia.org/wiki/Identificador_de_equipo_m%C3%B3vil) o el [IMSI](https://es.wikipedia.org/wiki/Identidad_internacional_de_abonado_m%C3%B3vil) de tu tarjeta SIM; mientras que ahora deben ser aplicaciones del sistema para hacerlo. Las aplicaciones del sistema solo son proporcionadas por el OEM o la distribución de Android.

### Usar las funciones de compartir integradas

Puedes evitar dar permiso a muchas aplicaciones para acceder a tus medios con las funciones de compartir integradas de Android. Muchas aplicaciones te permiten «compartir» un archivo con ellas para la subida de medios.

Por ejemplo, si quieres publicar una foto en Discord, puedes abrir tu gestor de archivos o galería y compartir esa foto con la aplicación de Discord, en lugar de conceder a Discord acceso completo a tus medios y fotos.
