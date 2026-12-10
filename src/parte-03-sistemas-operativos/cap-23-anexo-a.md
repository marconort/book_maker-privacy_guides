---
fuente: "upstream/privacyguides.org/docs/android/distributions.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Los mejores sistemas operativos Android"
titulo: "Distribuciones alternativas"
descripcion: Puedes reemplazar el sistema operativo de tu teléfono Android con estas alternativas seguras y respetuosas con la privacidad.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

Un **sistema operativo Android personalizado** (a veces denominado **ROM personalizada**) puede ser una forma de lograr un mayor nivel de privacidad y seguridad en tu dispositivo. Esto contrasta con la versión «de fábrica» de Android que viene con tu teléfono, y que a menudo está profundamente integrada con Google Play Services así como con otro software del fabricante.

Recomendamos instalar GrapheneOS si tienes un Google Pixel, ya que proporciona un endurecimiento de seguridad mejorado y características adicionales de privacidad. Las razones por las que no listamos otros sistemas operativos o dispositivos son las siguientes:

- A menudo tienen [seguridad más débil](cap-23.md#instalar-una-distribucion-personalizada).
- El soporte se retira frecuentemente cuando el mantenedor pierde interés o actualiza su dispositivo, lo que contrasta con el [ciclo de soporte](https://grapheneos.org/faq#device-lifetime) predecible que sigue GrapheneOS.
- Generalmente tienen pocas o ninguna mejora notable de privacidad o seguridad que haga que instalarlos valga la pena.

## GrapheneOS

<div class="admonition recommendation" markdown>

![Logo de GrapheneOS](../assets/images/android/grapheneos.svg#only-light){ align=right }
![Logo de GrapheneOS](../assets/images/android/grapheneos-dark.svg#only-dark){ align=right }

**GrapheneOS** es la mejor opción cuando se trata de privacidad y seguridad.

GrapheneOS proporciona [endurecimiento de seguridad](https://es.wikipedia.org/wiki/Hardening_(inform%C3%A1tica)) adicional y mejoras de privacidad. Tiene un [asignador de memoria endurecido](https://github.com/GrapheneOS/hardened_malloc), permisos de red y sensores, y otras varias [características de seguridad](https://grapheneos.org/features). GrapheneOS también viene con actualizaciones de firmware completas y compilaciones firmadas, por lo que el arranque verificado está totalmente admitido.

[:octicons-home-16: Página principal](https://grapheneos.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://grapheneos.org/faq#privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://grapheneos.org/faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://grapheneos.org/source){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://grapheneos.org/donate){ .card-link title="Contribuir" }

</div>

GrapheneOS admite [Google Play aislado (sandboxed)](https://grapheneos.org/usage#sandboxed-google-play), que ejecuta Google Play Services totalmente aislado como cualquier otra aplicación normal. Esto significa que puedes aprovechar la mayoría de Google Play Services, como las notificaciones push, dándote al mismo tiempo control total sobre sus permisos y acceso, y conteniéndolos en un [perfil de trabajo](cap-22.md#perfil-de-trabajo) o [perfil de usuario](cap-22.md#perfiles-de-usuario) específico de tu elección.

Los [teléfonos Google Pixel](cap-11-anexo.md#google-pixel) son los únicos dispositivos que actualmente cumplen con los [requisitos de seguridad hardware](https://grapheneos.org/faq#future-devices) de GrapheneOS. El Pixel 8 y posteriores admiten la Extensión de Etiquetado de Memoria (MTE) de ARM, una mejora de seguridad hardware que reduce drásticamente la probabilidad de que ocurran exploits a través de errores de corrupción de memoria. GrapheneOS amplía enormemente la cobertura de MTE en los dispositivos compatibles. Mientras que el sistema operativo de fábrica solo te permite optar por una implementación limitada de MTE vía una opción de desarrollador o el Programa de Protección Avanzada de Google, GrapheneOS cuenta con una implementación más robusta de MTE por defecto en el kernel del sistema, los componentes del sistema por defecto, y su navegador web Vanadium y su WebView.

GrapheneOS también proporciona un interruptor global para habilitar MTE en todas las aplicaciones instaladas por el usuario en :gear: **Ajustes** → **Seguridad y privacidad** → **Protección contra exploits** → **Etiquetado de memoria** → **Habilitar por defecto**. El sistema operativo también cuenta con interruptores por aplicación para optar por no usar MTE en aplicaciones que puedan fallar debido a problemas de compatibilidad.

### Comprobaciones de conectividad

Por defecto, Android realiza muchas conexiones de red a Google para realizar comprobaciones de conectividad DNS, para sincronizarse con la hora actual de la red, para comprobar tu conectividad de red, y para muchas otras tareas en segundo plano. GrapheneOS reemplaza estas con conexiones a servidores operados por GrapheneOS y sujetos a su política de privacidad. Esto oculta información como tu dirección IP [de Google](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios), pero significa que es trivial para un administrador en tu red o ISP ver que estás haciendo conexiones a `grapheneos.network`, `grapheneos.org`, etc. y deducir qué sistema operativo estás usando.

Si quieres ocultar información como esta de un adversario en tu red o ISP, **debes** usar una [VPN de confianza](cap-17-anexo.md) además de cambiar la configuración de comprobación de conectividad a **Estándar (Google)**. Se puede encontrar en :gear: **Ajustes** → **Red e internet** → **Comprobaciones de conectividad a internet**. Esta opción te permite conectarte a los servidores de Google para las comprobaciones de conectividad, que, junto con el uso de una VPN, te ayuda a mezclarte con un grupo mayor de dispositivos Android.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- Debe ser software de código abierto.
- Debe admitir el bloqueo del bootloader con soporte para claves AVB personalizadas.
- Debe recibir actualizaciones importantes de Android en un plazo de 0-1 meses desde su lanzamiento.
- Debe recibir actualizaciones de funciones de Android (versión menor) en un plazo de 0-14 días desde su lanzamiento.
- Debe recibir parches de seguridad regulares en un plazo de 0-5 días desde su lanzamiento.
- **No** debe venir «rooteado» de fábrica.
- **No** debe habilitar Google Play Services por defecto.
- **No** debe requerir modificación del sistema para admitir Google Play Services.
