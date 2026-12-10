---
fuente: "upstream/privacyguides.org/docs/os/windows/index.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de Windows"
icon: material/microsoft-windows
descripcion: Microsoft Windows es un sistema operativo común que es extremadamente poco privado por defecto. Nuestra guía cubre hacer algunas mejoras en tu ordenador sin reemplazar tu sistema operativo.
---

<!--
SPDX-FileCopyrightText: 2024-2026 Jonah Aragon
SPDX-FileCopyrightText: 2024-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

**Microsoft Windows** es un sistema operativo común que viene con muchos PC por defecto. Las siguientes guías tienen como objetivo proporcionar algunas formas de mejorar la privacidad y reducir la telemetría y los datos predeterminados almacenados desactivando algunas funciones innecesarias. Con el tiempo, Microsoft añade funciones al sistema operativo que a veces pueden depender de servicios basados en la nube. Estas funciones a menudo requerirán ciertos tipos de [datos opcionales](https://privacy.microsoft.com/data-collection-windows) que a veces se envían a servidores remotos para su procesamiento.

Uno de los ejemplos más recientes fue llamado **Recall**, una parte del conjunto de funciones de IA de Copilot. Recall captura periódicamente capturas de pantalla de todo lo que has visto en tu PC para mostrártelo en una fecha posterior. Estas funciones «útiles» crean metadatos considerables que pueden ser analizados forenseamente. En la mayoría de los casos el historial de navegación es suficiente y esta función puede desactivarse de forma segura. Las principales preocupaciones con Recall era que los datos se almacenan en una base de datos local que se descifra cuando tu dispositivo se enciende, lo que significa que es un objetivo fácil para los piratas informáticos si el dispositivo llega a infectarse con malware. Recall no redactará información sensible como contraseñas copiadas o información financiera de la base de datos, pero sí protege contra hacer capturas de pantalla de cualquier contenido protegido por derechos de autor protegido por sistemas de gestión de derechos digitales (DRM).

Desafortunadamente, esta función se añadió sin pensar demasiado en las implicaciones de privacidad de tener dicha función activada por defecto (que ahora [ya no lo está](https://wired.com/story/microsoft-recall-off-default-security-concerns)). Sin embargo, no es un ejemplo aislado. Otro ejemplo fue Microsoft automáticamente [habilitando las copias de seguridad de carpetas en OneDrive](https://neowin.net/news/windows-11-is-now-automatically-enabling-onedrive-folder-backup-without-asking-permission) en nuevas instalaciones de Windows 11 sin pedir permiso.

Puedes mejorar tu privacidad y seguridad en Windows sin descargar ninguna herramienta de terceros con estas guías:

- Instalación inicial (próximamente)
- [Configuración de directivas de grupo](cap-19-anexo.md)
- Configuración de privacidad (próximamente)
- Aislamiento de aplicaciones (próximamente)
- Endurecimiento de la seguridad (próximamente)

<div class="admonition example" markdown>
<p class="admonition-title">Esta sección es nueva</p>

Esta sección es un trabajo en progreso, porque lleva considerablemente más tiempo y esfuerzo hacer que una instalación de Windows sea más amigable con la privacidad que otros sistemas operativos.

</div>

## Notas sobre privacidad

Microsoft Windows, particularmente aquellas versiones dirigidas a consumidores como la versión **Home**, a menudo no priorizan las funciones amigables con la privacidad por [defecto](https://theguardian.com/technology/2015/jul/31/windows-10-microsoft-faces-criticism-over-privacy-default-settings). Como resultado, a menudo vemos más [recopilación de datos](https://es.wikipedia.org/wiki/Cr%C3%ADticas_a_Microsoft#Telemetr%C3%ADa_y_recopilaci%C3%B3n_de_datos) de la necesaria, sin ninguna advertencia real de que este es el comportamiento predeterminado. En un intento de competir con Google en el espacio publicitario, [Cortana](https://es.wikipedia.org/wiki/Cortana_(asistente_virtual)) ha incluido identificadores únicos como un «ID de publicidad» para correlacionar el uso y ayudar a los anunciantes en publicidad dirigida. En el lanzamiento, la telemetría no se podía desactivar en las ediciones no empresariales de Windows 10. Todavía no se puede desactivar, pero Microsoft añadió la capacidad de [reducir](https://extremetech.com/computing/243079-upcoming-windows-update-reduces-spying-microsoft-still-mum-data-collects) los datos que envían.

Con Windows 11 hay una serie de restricciones o valores predeterminados como:

- Requerir el uso de una cuenta de Microsoft en lugar de una cuenta local.
- Hacer más difícil encontrar las opciones de cuenta local para Windows **Pro** y **Enterprise**.
- Habilitar todas las opciones de recopilación de datos por defecto, requiriendo que los usuarios «opten por no participar» (opt out).
- Integrar fuertemente servicios de Microsoft como Bing, OneDrive y Teams de formas difíciles de eliminar y presentadas como la única opción para los usuarios.
- Establecer el navegador predeterminado siempre en Edge, o volver a Edge si se ha cambiado.
- Añadir funciones de IA basadas en la nube a muchas áreas en Windows y varias aplicaciones de Microsoft.
- Almacenar innecesariamente datos sensibles. Incluso los datos que se almacenan localmente y no si se envían a Microsoft siguen siendo un objetivo para piratas informáticos o malware en tu dispositivo.

Microsoft a menudo usa la función de actualizaciones automáticas para añadir nueva funcionalidad a tu dispositivo y hacer cambios que recopilan tus datos y están habilitados por defecto. Algunas [funciones de privacidad](https://blogs.windows.com/windows-insider/2023/11/16/previewing-changes-in-windows-to-comply-with-the-digital-markets-act-in-the-european-economic-area) como la opción de *opt out* de sincronizar una cuenta de Microsoft en línea con Windows, requieren que selecciones un país en el EEE (Espacio Económico Europeo) durante la instalación. Se puede cambiar a tu país real después de que Windows esté instalado.

## Ediciones de Windows

Muchas características críticas de privacidad y seguridad están desafortunadamente bloqueadas detrás de ediciones de Windows de mayor coste, en lugar de estar disponibles en Windows **Home**. Algunas características que faltan en **Home** incluyen el Cifrado de Unidad BitLocker, Hyper-V y Windows Sandbox. En nuestras guías de Windows cubriremos cómo usar todas estas características adecuadamente, por lo que tener una edición premium de Windows será necesario.

Windows **Enterprise** proporciona la mayor flexibilidad cuando se trata de configurar los ajustes de privacidad y seguridad incorporados en Windows. Por ejemplo, son las únicas ediciones que te permiten habilitar el nivel más alto de restricciones en los datos enviados a Microsoft vía herramientas de telemetría. Desafortunadamente, Enterprise no está disponible para compra al por menor, por lo que puede no estar disponible para ti.

La mejor versión disponible para compra *al por menor* es Windows **Pro** ya que tiene casi todas las características que querrás usar para asegurar tu dispositivo, incluyendo BitLocker, Hyper-V, etc. Lo único que falta son algunas de las limitaciones más restrictivas sobre la telemetría de Microsoft, desafortunadamente.

Estudiantes y profesores pueden obtener una licencia de Windows **Education** (equivalente a Enterprise) o **Pro Education** (equivalente a Pro) de forma gratuita, incluso en dispositivos personales, de su institución educativa. Muchas escuelas se asocian con Microsoft vía OnTheHub o Microsoft Azure for Education, por lo que puedes consultar esos sitios o la página de beneficios de tu escuela para ver si calificas. El hecho de que puedas obtener estas licencias o no depende enteramente de tu institución. Esta puede ser la mejor manera para muchas personas de obtener una edición de nivel Enterprise de Windows para uso personal. No hay riesgos adicionales de privacidad o seguridad asociados con el uso de una licencia de Education en comparación con las versiones al por menor.

No se recomienda usar versiones modificadas de terceros de Windows como Windows AME. Dado que las versiones modificadas de Windows como Windows AME no reciben actualizaciones, las funciones de seguridad y las definiciones de antivirus en Windows Defender se quedarán por detrás del panorama de amenazas actual, abriéndote a ataques, haciéndote así aún menos seguro.

## Obtener Windows

Actualmente, solo las claves de licencia de Windows 11 están disponibles para su compra, pero estas claves también funcionarán en Windows 10, por lo que aún puedes comprar una clave de Windows 11 Pro para activar una instalación de Windows 10.

La [Media Creation Tool](https://microsoft.com/software-download/windows11) oficial es la mejor manera de poner un instalador de Windows en una unidad flash USB. Herramientas de terceros como Rufus o Etcher pueden modificar inesperadamente los archivos, lo que podría llevar a problemas de arranque u otros problemas al instalar.

Esta herramienta solo te permite instalar una instalación **Home** o **Pro**, ya que no hay descargas disponibles públicamente para la edición Windows **Enterprise**. Si tienes una clave de licencia **Enterprise**, puedes actualizar fácilmente una instalación **Pro**. Para hacer esto, instala Windows **Pro** sin introducir una clave de licencia durante la configuración, luego introduce tu clave **Enterprise** en la aplicación Configuración después de completar la instalación. Tu instalación **Pro** se actualizará a **Enterprise** automáticamente después de introducir una clave de licencia válida.

Si estás instalando una licencia **Education**, típicamente tendrás un enlace de descarga privado que se proporcionará junto con tu clave de licencia cuando la obtengas del portal de beneficios de tu institución.
