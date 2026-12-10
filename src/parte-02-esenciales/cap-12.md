---
fuente: "upstream/privacyguides.org/docs/device-integrity.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Integridad del dispositivo"
icon: material/security
descripcion: Estas herramientas se pueden usar para comprobar si tus dispositivos han sido comprometidos.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Estas herramientas se pueden usar para validar la integridad de tus dispositivos móviles y comprobarlos en busca de indicadores de compromiso por parte de spyware y malware como Pegasus, Predator o KingsPawn. Esta página se centra en la **seguridad móvil**, porque los dispositivos móviles típicamente tienen sistemas de solo lectura con configuraciones bien conocidas, por lo que detectar modificaciones maliciosas es más fácil que en los sistemas de escritorio tradicionales. Podemos ampliar el enfoque de esta página en el futuro.

<div class="admonition note" markdown>
<p class="admonition-title">Este es un tema avanzado</p>

Estas herramientas pueden proporcionar utilidad para ciertos individuos. Proporcionan funcionalidad que la mayoría de la gente no necesita preocuparse, y a menudo requieren un conocimiento técnico más profundo para usarse eficazmente.

</div>

Es **crítico** entender que escanear tu dispositivo en busca de indicadores públicos de compromiso **no es suficiente** para determinar que un dispositivo está «limpio» y no ha sido objetivo de una herramienta de spyware particular. Depender de estas herramientas de escaneo disponibles públicamente puede pasar por alto desarrollos de seguridad recientes y darte una falsa sensación de seguridad.

## Consejo general

La mayoría de los exploits a nivel de sistema en dispositivos móviles modernos —especialmente los compromisos de zero-click— son no persistentes, lo que significa que no permanecerán ni se ejecutarán automáticamente después de un reinicio. Por esta razón, recomendamos encarecidamente reiniciar tu dispositivo regularmente. Recomendamos a todo el mundo reiniciar sus dispositivos al menos una vez por semana, pero si el malware no persistente es una preocupación particular para ti, nosotros y muchos expertos en seguridad recomendamos un calendario de reinicio diario.

Esto significa que un atacante tendría que re-infectar regularmente tu dispositivo para retener el acceso, aunque señalaremos que esto no es imposible. Reiniciar tu dispositivo tampoco te protegerá contra el malware *persistente*, pero esto es menos común en dispositivos móviles debido a las funciones de seguridad modernas como el arranque seguro/verificado.

## Información post-compromiso y exención de responsabilidad

Si alguna de las siguientes herramientas indica un posible compromiso por spyware como Pegasus, Predator o KingsPawn, te aconsejamos que contactes con:

- Si eres un defensor de los derechos humanos, periodista o de una organización de la sociedad civil: el [Security Lab de Amnistía Internacional](https://securitylab.amnesty.org/contact-us)
- Si un dispositivo empresarial o gubernamental ha sido comprometido: el enlace de seguridad adecuado en tu empresa, departamento o agencia
- La policía local

**No podemos ayudarte directamente más allá de esto.** Estamos encantados de discutir tu situación o circunstancias específicas y revisar tus resultados en nuestros espacios [comunitarios](https://discuss.privacyguides.net), pero es poco probable que podamos ayudarte más allá de lo que está escrito en esta página.

Las herramientas de esta página solo son capaces de detectar indicadores de compromiso, no de eliminarlos. Si te preocupa haber sido comprometido, te aconsejamos que:

- Consideres reemplazar el dispositivo por completo
- Consideres cambiar tu número SIM/eSIM
- No restaures desde una copia de seguridad, porque esa copia de seguridad puede estar comprometida

Estas herramientas proporcionan análisis basado en la información a la que tienen capacidad de acceder desde tu dispositivo, y en indicadores de compromiso de acceso público. Es importante tener en cuenta dos cosas:

1. Los indicadores de compromiso son solo eso: *indicadores*. No son un hallazgo definitivo, y ocasionalmente pueden ser **falsos positivos**. Si se detecta un indicador de compromiso, significa que deberías investigar más a fondo la amenaza *potencial*.
2. Los indicadores de compromiso que estas herramientas buscan son publicados por organizaciones de investigación de amenazas, ¡pero no todos los indicadores se ponen a disposición del público! Esto significa que estas herramientas pueden presentar un **falso negativo**, si tu dispositivo está infectado con spyware que no es detectado por ninguno de los indicadores públicos. Un soporte forense digital fiable y completo, y la triage, requieren acceso a indicadores no públicos, investigación e inteligencia de amenazas.

## Herramientas de verificación externas

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

Las herramientas de verificación externas se ejecutan en tu ordenador y escanean tu dispositivo móvil en busca de rastros forenses, que son útiles para identificar un posible compromiso.

<div class="admonition danger" markdown>
<p class="admonition-title">Peligro</p>

Los indicadores públicos de compromiso son insuficientes para determinar que un dispositivo está «limpio» y no ha sido objetivo de una herramienta de spyware particular. Depender únicamente de los indicadores públicos puede pasar por alto rastros forenses recientes y dar una falsa sensación de seguridad.

Un soporte forense digital fiable y completo, y la triage, requieren acceso a indicadores no públicos, investigación e inteligencia de amenazas.

Dicho soporte está disponible para la sociedad civil a través del [Security Lab de Amnistía Internacional](https://amnesty.org/en/tech) o la [Línea de Ayuda de Seguridad Digital de Access Now](https://accessnow.org/help).

</div>

Estas herramientas pueden activar falsos positivos. Si alguna de estas herramientas encuentra indicadores de compromiso, necesitas investigar más a fondo para determinar tu riesgo real. Algunos informes pueden ser falsos positivos basados en sitios web que has visitado en el pasado, y los hallazgos que tienen muchos años probablemente sean falsos positivos o indiquen un compromiso anterior (y ya no activo).

### Mobile Verification Toolkit

<div class="admonition recommendation" markdown>

![Logo de MVT](assets/images/device-integrity/mvt.webp#only-light){ align=right }
![Logo de MVT](assets/images/device-integrity/mvt-dark.png#only-dark){ align=right }

**Mobile Verification Toolkit** (**MVT**) es una colección de utilidades que simplifica y automatiza el proceso de escanear dispositivos móviles en busca de posibles rastros de orientación o infección por campañas de spyware conocidas. MVT fue desarrollado por Amnistía Internacional y lanzado en 2021 en el contexto del [Proyecto Pegasus](https://forbiddenstories.org/about-the-pegasus-project).

[:octicons-home-16: Página principal](https://mvt.re){ .md-button .md-button--primary }
[:octicons-code-16:](https://github.com/mvt-project/mvt){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-apple: macOS](https://docs.mvt.re/en/latest/install)
- [:simple-linux: Linux](https://docs.mvt.re/en/latest/install)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Usar MVT es insuficiente para determinar que un dispositivo está «limpio» y no ha sido objetivo de una herramienta de spyware particular.

</div>

MVT es *más* útil para escanear dispositivos iOS. Android almacena muy poca información de diagnóstico útil para la triage de posibles compromisos, y debido a esto, las capacidades de `mvt-android` también son limitadas. Por otro lado, las copias de seguridad cifradas de iTunes de iOS proporcionan un subconjunto de archivos suficientemente grande almacenados en el dispositivo para detectar artefactos sospechosos en muchos casos. Dicho esto, MVT sigue proporcionando herramientas bastante útiles tanto para el análisis de iOS como de Android.

Si usas iOS y estás en alto riesgo, tenemos tres sugerencias adicionales para ti:

1. Crea y mantén copias de seguridad regulares (mensuales) de iTunes. Esto te permite encontrar y diagnosticar infecciones pasadas más tarde con MVT, si se descubren nuevas amenazas en el futuro.
2. Activa los registros *sysdiagnose* a menudo y haz copias de seguridad externas. Estos registros pueden proporcionar datos invaluables a futuros investigadores forenses si es necesario.

   El proceso para hacerlo varía según el modelo, pero puedes activarlo en teléfonos más nuevos manteniendo pulsados *Encendido* + *Subir volumen* + *Bajar volumen* hasta que sientas una breve vibración. Después de unos minutos, el registro *sysdiagnose* con marca de tiempo aparecerá en **Ajustes** > **Privacidad y seguridad** > **Análisis y mejoras** > **Datos de análisis**.
3. Activa el [Modo de bloqueo](https://support.apple.com/guide/iphone/use-lockdown-mode-iph845f6f40c/ios).

MVT te permite realizar escaneos/análisis más profundos si tu dispositivo tiene jailbreak. A menos que sepas lo que estás haciendo, **no hagas jailbreak ni root a tu dispositivo.** Hacer jailbreak a tu dispositivo lo expone a riesgos de seguridad considerables.

### iMazing (iOS)

<div class="admonition recommendation" markdown>

![Logo de iMazing](assets/images/device-integrity/imazing.png){ align=right }

**iMazing** proporciona una herramienta gratuita de análisis de spyware para dispositivos iOS que actúa como envoltorio GUI para [MVT](#mobile-verification-toolkit). Esto puede ser mucho más fácil de ejecutar en comparación con MVT en sí, que es una herramienta de línea de comandos diseñada para tecnólogos e investigadores forenses.

[:octicons-home-16: Página principal](https://imazing.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://imazing.com/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://imazing.com/spyware-analyzer){ .card-link title="Documentación" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://imazing.com/download)
- [:simple-apple: macOS](https://imazing.com/download)

</details>

</div>

iMazing automatiza e interactivamente te guía a través del proceso de usar [MVT](#mobile-verification-toolkit) para escanear tu dispositivo en busca de indicadores de compromiso de acceso público publicados por varios investigadores de amenazas. Toda la información y advertencias que se aplican a MVT se aplican a esta herramienta también, por lo que sugerimos que también te familiarices con las notas sobre MVT en las secciones anteriores.

## Verificación en el propio dispositivo

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

Estas son aplicaciones que puedes instalar y que comprueban tu dispositivo y sistema operativo en busca de signos de manipulación, y validan la identidad de tu dispositivo.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Usar estas aplicaciones es insuficiente para determinar que un dispositivo está «limpio» y no ha sido objetivo de una herramienta de spyware particular.

</div>

### Auditor (Android)

<div class="admonition recommendation" markdown>

![Logo de Auditor](assets/images/device-integrity/auditor.svg#only-light){ align=right }
![Logo de Auditor](assets/images/device-integrity/auditor-dark.svg#only-dark){ align=right }

**Auditor** es una aplicación que aprovecha las características de seguridad hardware para proporcionar monitorización de la integridad del dispositivo validando activamente la identidad de un dispositivo y la integridad de su sistema operativo. Actualmente, solo funciona con GrapheneOS o el sistema operativo de fábrica para [dispositivos compatibles](https://attestation.app/about#device-support).

[:octicons-home-16: Página principal](https://attestation.app){ .md-button .md-button--primary }
[:octicons-eye-16:](https://attestation.app/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://attestation.app/about){ .card-link title="Documentación" }
[:octicons-code-16:](https://attestation.app/source){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://attestation.app/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=app.attestation.auditor.play)
- [:simple-github: GitHub](https://github.com/GrapheneOS/Auditor/releases)
- [:material-cube-outline: GrapheneOS App Store](https://github.com/GrapheneOS/Apps/releases)

</details>

</div>

Auditor no es una herramienta de escaneo/análisis como algunas otras herramientas de esta página. Más bien, usa el almacén de claves respaldado por hardware de tu dispositivo para permitirte verificar la identidad de tu dispositivo y obtener la garantía de que el propio sistema operativo no ha sido manipulado o degradado mediante arranque verificado. Esto proporciona una comprobación de integridad muy robusta del propio dispositivo, pero no comprueba necesariamente si las aplicaciones a nivel de usuario que se ejecutan en tu dispositivo son maliciosas.

Auditor realiza atestación y detección de intrusiones con **dos** dispositivos, un *auditado* (el dispositivo que se verifica) y un *auditor* (el dispositivo que realiza la verificación). El auditor puede ser cualquier dispositivo Android 10+ (o un servicio web remoto operado por [GrapheneOS](cap-23-anexo-a.md#grapheneos)), mientras que el auditado debe ser un dispositivo específicamente [compatible](https://attestation.app/about#device-support). Auditor funciona:

- Usando un modelo de [Confianza en el primer uso (TOFU)](https://es.wikipedia.org/wiki/Confianza_en_el_primer_uso) entre un *auditor* y un *auditado*, el par establece una clave privada en el [almacén de claves respaldado por hardware](https://source.android.com/security/keystore) del *Auditor*.
- El *auditor* puede ser otra instancia de la aplicación Auditor o el [Servicio de Atestación Remota](https://attestation.app).
- El *auditor* registra el estado y la configuración actuales del *auditado*.
- Si se produce una manipulación con el sistema operativo del *auditado* después de que el emparejamiento se haya completado, el auditor será consciente del cambio en el estado y las configuraciones del dispositivo.
- Se te alertará del cambio.

Es importante señalar que Auditor solo puede detectar eficazmente cambios **después** del emparejamiento inicial, no necesariamente durante o antes debido a su modelo TOFU. Para asegurarte de que tu hardware y sistema operativo son genuinos, [realiza la atestación local](https://grapheneos.org/install/web#verifying-installation) inmediatamente después de que el dispositivo haya sido instalado y antes de cualquier conexión a internet.

No se envía información personal identificable al servicio de atestación. Recomendamos que te registres con una cuenta anónima y actives la atestación remota para una monitorización continua.

Si tu [modelo de amenazas](cap-02.md) requiere ocultar tu dirección IP del servicio de atestación, podrías considerar usar [Orbot](cap-35.md#orbot) o una [VPN](cap-17.md).
