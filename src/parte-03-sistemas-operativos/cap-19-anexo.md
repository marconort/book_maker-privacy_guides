---
fuente: "upstream/privacyguides.org/docs/os/windows/group-policies.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Configuración de directivas de grupo"
descripcion: Una guía rápida para configurar las directivas de grupo para hacer que Windows sea un poco más respetuoso con la privacidad.
---

<!--
SPDX-FileCopyrightText: 2024-2026 Jonah Aragon
SPDX-FileCopyrightText: 2024-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Fuera de modificar el propio registro, el **Editor de directivas de grupo local** es la forma más potente de cambiar muchos aspectos de tu sistema sin instalar herramientas de terceros. Cambiar esta configuración requiere la [Edición Pro](cap-19.md#ediciones-de-windows) o superior.

Esta configuración debería establecerse en una instalación nueva de Windows. Establecerla en tu instalación existente debería funcionar, pero puede introducir un comportamiento impredecible y se hace bajo tu propio riesgo.

Todas estas configuraciones tienen una explicación adjunta en el editor de directivas de grupo que explica exactamente qué hacen, generalmente con gran detalle. Presta atención a esas descripciones a medida que haces cambios, para que sepas exactamente qué estamos recomendando aquí. También hemos explicado algunas de nuestras elecciones a continuación siempre que la explicación incluida con Windows era inadecuada.

## Plantillas administrativas

Puedes encontrar esta configuración abriendo `gpedit.msc` y navegando a **Directiva de equipo local** > **Configuración del equipo** > **Plantillas administrativas** en la barra lateral izquierda. Los encabezados en esta página corresponden a carpetas/subcarpetas dentro de Plantillas administrativas, y los puntos de viñeta corresponden a directivas individuales.

Para cambiar cualquier directiva de grupo, haz doble clic en ella y selecciona Habilitar o Deshabilitar en la parte superior de la ventana que aparece dependiendo de las recomendaciones a continuación. Algunas directivas de grupo tienen configuraciones adicionales que se pueden configurar, y si ese es el caso, la configuración adecuada se indica a continuación también.

### Sistema

#### Device Guard

- Activar la seguridad basada en virtualización: **Habilitada**
    - Nivel de seguridad de la plataforma: **Arranque seguro y protección DMA**
    - Configuración de lanzamiento seguro: **Habilitada**

#### Administración de comunicaciones de internet

- Desactivar el Programa de mejora de la experiencia del cliente de Windows: **Habilitada**
- Desactivar el Informe de errores de Windows: **Habilitada**
- Desactivar el Programa de mejora de la experiencia del cliente de Windows Messenger: **Habilitada**

Ten en cuenta que desactivar el Programa de mejora de la experiencia del cliente de Windows también desactiva algunas otras funciones de rastreo que también se pueden controlar individualmente con la directiva de grupo. No las listamos todas aquí ni las desactivamos porque esta configuración las cubre.

#### Directivas del sistema operativo

- Permitir el historial del portapapeles: **Deshabilitada**
- Permitir la sincronización del portapapeles entre dispositivos: **Deshabilitada**
- Habilita el feed de actividad: **Deshabilitada**
- Permitir la publicación de actividades del usuario: **Deshabilitada**
- Permitir la subida de actividades del usuario: **Deshabilitada**

#### Perfiles de usuario

- Desactivar el ID de publicidad: **Habilitada**

### Componentes de Windows

#### Directivas de reproducción automática

AutoRun y AutoPlay son funciones que permiten a Windows ejecutar un script o realizar otra tarea cuando se conecta un dispositivo, a veces evitando medidas de seguridad que implican el consentimiento del usuario. Esto podría permitir que dispositivos no confiables ejecuten código malicioso sin tu conocimiento. Es una mejor práctica de seguridad desactivar estas funciones, y simplemente abrir los archivos en tus discos externos manualmente.

- Desactivar AutoPlay: **Habilitada**
- No permitir AutoRun para dispositivos no de volumen: **Habilitada**
- Establecer el comportamiento predeterminado para AutoRun: **Habilitada**
    - Comportamiento predeterminado de AutoRun: **No ejecutar ningún comando AutoRun**

#### Cifrado de unidad BitLocker

Puede que desees volver a cifrar tu unidad del sistema operativo después de cambiar esta configuración.

- Elegir el método de cifrado de unidad y la intensidad del cifrado (Windows Vista, Windows Server 2008, Windows 7): **Habilitada**
    - Seleccionar el método de cifrado: **AES-256**

Establecer la intensidad del cifrado para la directiva de Windows 7 sigue aplicando esa intensidad a las versiones más nuevas de Windows.

##### Unidades del sistema operativo

- Requerir autenticación adicional al inicio: **Habilitada**
- Permitir PIN mejorados para el inicio: **Habilitada**

A pesar de los nombres de estas directivas, esto no te *requiere* hacer nada por defecto, pero desbloqueará la *opción* de tener una configuración más compleja (como requerir un PIN al inicio además del TPM) en el asistente de configuración de BitLocker.

#### Contenido en la nube

- Desactivar contenido optimizado para la nube: **Habilitada**
- Desactivar el estado de contenido de la cuenta de consumidor en la nube: **Habilitada**
- No mostrar consejos de Windows: **Habilitada**
- Desactivar las experiencias de consumidor de Microsoft: **Habilitada**

#### Interfaz de usuario de credenciales

- Requerir ruta de confianza para la entrada de credenciales: **Habilitada**
- Evitar el uso de preguntas de seguridad para cuentas locales: **Habilitada**

#### Recopilación de datos y compilaciones de vista previa

- Permitir datos de diagnóstico: **Habilitada**
    - Opciones: **Enviar datos de diagnóstico requeridos** (Edición Pro); o
    - Opciones: **Datos de diagnóstico desactivados** (Edición Enterprise o Education)
- Limitar la recopilación de registros de diagnóstico: **Habilitada**
- Limitar la recopilación de volcados: **Habilitada**
- Limitar los datos de diagnóstico opcionales para Desktop Analytics: **Habilitada**
    - Opciones: **Deshabilitar la recopilación de Desktop Analytics**
- No mostrar notificaciones de comentarios: **Habilitada**

#### Explorador de archivos

- Desactivar las funciones basadas en cuenta, recientes, favoritos y archivos recomendados en el Explorador de archivos: **Habilitada**

#### MDM

- Deshabilitar la inscripción MDM: **Habilitada**

#### OneDrive

- Guardar documentos en OneDrive por defecto: **Deshabilitada**
- Evitar que OneDrive genere tráfico de red hasta que el usuario inicie sesión en OneDrive: **Habilitada**
- Evitar el uso de OneDrive para el almacenamiento de archivos: **Habilitada**

Esta última configuración deshabilita OneDrive en tu sistema; asegúrate de cambiarla a **Deshabilitada** si usas OneDrive.

#### Push To Install

- Desactivar el servicio Push To Install: **Habilitada**

#### Búsqueda

- Permitir Cortana: **Deshabilitada**
- No buscar en la web ni mostrar resultados web en la Búsqueda: **Habilitada**
- Establecer qué información se comparte en la Búsqueda: **Habilitada**
    - Tipo de información: **Información anónima**

#### Sincronizar tu configuración

- No sincronizar: **Habilitada**

#### Entrada de texto

- Mejorar el reconocimiento de entintado y escritura: **Deshabilitada**

#### Windows AI

<div class="admonition info" markdown>
<p class="admonition-title">Windows Recall</p>

Windows 11 introdujo recientemente una función llamada **Recall**, que registra toda tu actividad y crea un archivo buscable de ese historial de actividad. Esto es una vulnerabilidad masiva de privacidad, porque esos archivos pueden almacenar potencialmente información altamente sensible (esencialmente cualquier cosa mostrada en tu pantalla), y el malware sin permisos especiales ni acceso de administrador puede [acceder](https://github.com/xaitax/TotalRecall) trivialmente a toda la base de datos de Recall en cualquier momento después de que se desbloquee.

</div>

- Desactivar el guardado de instantáneas para usar con Recall: **Habilitada**

#### Informe de errores de Windows

- No enviar datos adicionales: **Habilitada**
- Consentimiento > Configurar consentimiento predeterminado: **Habilitada**
    - Nivel de consentimiento: **Preguntar siempre antes de enviar datos**
