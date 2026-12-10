---
fuente: "upstream/privacyguides.org/docs/android/obtaining-apps.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Obtención de aplicaciones"
descripcion: Recomendamos estos métodos para obtener aplicaciones en Android sin interactuar con Google Play Services.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Hay muchas formas de obtener aplicaciones Android de forma privada, incluso desde la Play Store, sin interactuar con Google Play Services. Recomendamos los siguientes métodos para obtener aplicaciones en Android, listados en orden de preferencia.

## Obtainium

<div class="admonition recommendation" markdown>

![Logo de Obtainium](../assets/images/android/obtainium.svg){ align=right }

**Obtainium** es un gestor de aplicaciones que te permite instalar y actualizar aplicaciones directamente desde la página de versiones del propio desarrollador (es decir, GitHub, GitLab, el sitio web del desarrollador, etc.), en lugar de una tienda/repositorio centralizado de aplicaciones. Admite actualizaciones automáticas en segundo plano en Android 12 y superior.

[:octicons-repo-16: Repositorio](https://github.com/ImranR98/Obtainium#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/ImranR98/Obtainium/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ImranR98/Obtainium){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://github.com/sponsors/ImranR98){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-github: GitHub](https://github.com/ImranR98/Obtainium/releases)

</details>

</div>

Obtainium te permite descargar archivos APK instaladores de una amplia variedad de fuentes, y depende de ti asegurarte de que esas fuentes y aplicaciones sean legítimas. Por ejemplo, usar Obtainium para instalar Signal desde [la página de APK de Signal](https://signal.org/android/apk) debería estar bien, pero instalar desde repositorios APK de terceros como Aptoide o APKPure puede plantear riesgos adicionales. El riesgo de instalar una *actualización* maliciosa es menor, porque Android mismo verifica que todas las actualizaciones de aplicaciones estén firmadas por el mismo desarrollador que la aplicación existente en tu teléfono antes de instalarlas.

## GrapheneOS App Store

La tienda de aplicaciones de GrapheneOS está disponible en [GitHub](https://github.com/GrapheneOS/Apps/releases). Admite Android 12 y superior y es capaz de actualizarse a sí misma. La tienda de aplicaciones tiene aplicaciones independientes construidas por el proyecto GrapheneOS como el [Auditor](cap-12.md#auditor-android), la [Cámara](cap-23-anexo-b.md#secure-camera) y el [Visor de PDF](cap-23-anexo-b.md#secure-pdf-viewer). Si buscas estas aplicaciones, te recomendamos encarecidamente que las obtengas de la tienda de aplicaciones de GrapheneOS en lugar de la Play Store, ya que las aplicaciones en su tienda están firmadas por la propia firma del proyecto GrapheneOS a la que Google no tiene acceso.

## Aurora Store

La Google Play Store requiere una cuenta de Google para iniciar sesión, lo cual no es bueno para la privacidad. Puedes evitar esto usando un cliente alternativo, como Aurora Store.

<div class="admonition recommendation" markdown>

![Logo de Aurora Store](../assets/images/android/aurora-store.webp){ align=right }

**Aurora Store** es un cliente de la Google Play Store que no requiere una cuenta de Google, Google Play Services ni microG para descargar aplicaciones.

[:octicons-home-16: Página principal](https://auroraoss.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://gitlab.com/AuroraOSS/AuroraStore/-/blob/master/POLICY.md){ .card-link title="Política de privacidad" }
[:octicons-code-16:](https://gitlab.com/AuroraOSS/AuroraStore){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-gitlab: GitLab](https://gitlab.com/AuroraOSS/AuroraStore/-/releases)

</details>

</div>

Aurora Store no te permite descargar aplicaciones de pago con su función de cuenta anónima. Opcionalmente puedes iniciar sesión con tu cuenta de Google con Aurora Store para descargar aplicaciones que hayas comprado, lo que sí da acceso a Google a la lista de aplicaciones que has instalado. Sin embargo, sigues beneficiándote de no requerir el cliente completo de Google Play y Google Play Services o microG en tu dispositivo.

## Manualmente con notificaciones RSS

Para aplicaciones que se lanzan en plataformas como GitHub y GitLab, puede que puedas añadir un feed RSS a tu [agregador de noticias](cap-42.md) que te ayudará a estar al tanto de las nuevas versiones.

![RSS APK](../assets/images-localized/android/rss-apk-light.png#only-light) ![RSS APK](../assets/images-localized/android/rss-apk-dark.png#only-dark) ![Cambios APK](../assets/images-localized/android/rss-changes-light.png#only-light) ![Cambios APK](../assets/images-localized/android/rss-changes-dark.png#only-dark)

### GitHub

En GitHub, usando [Secure Camera](cap-23-anexo-b.md#secure-camera) como ejemplo, navegarías a su [página de versiones](https://github.com/GrapheneOS/Camera/releases) y añadirías `.atom` a la URL:

`https://github.com/GrapheneOS/Camera/releases.atom`

### GitLab

En GitLab, usando [Aurora Store](#aurora-store) como ejemplo, navegarías a su [repositorio del proyecto](https://gitlab.com/AuroraOSS/AuroraStore) y añadirías `/-/tags?format=atom` a la URL:

`https://gitlab.com/AuroraOSS/AuroraStore/-/tags?format=atom`

### Verificación de huellas dactilares de APK

Si descargas archivos APK para instalar manualmente, puedes verificar su firma con la herramienta [`apksigner`](https://developer.android.com/studio/command-line/apksigner), que es parte de las [build-tools](https://developer.android.com/studio/releases/build-tools) de Android.

1. Instala [Java JDK](https://oracle.com/java/technologies/downloads).

2. Descarga las [herramientas de línea de comandos de Android Studio](https://developer.android.com/studio#command-tools).

3. Extrae el archivo descargado:

    ```bash
    unzip commandlinetools-*.zip
    cd cmdline-tools
    ./bin/sdkmanager --sdk_root=./ "build-tools;29.0.3"
    ```

4. Ejecuta el comando de verificación de firma:

    ```bash
    ./build-tools/29.0.3/apksigner verify --print-certs ../Camera-37.apk
    ```

5. Los hashes resultantes se pueden comparar entonces con otra fuente. Algunos desarrolladores como Signal [muestran las huellas dactilares](https://signal.org/android/apk) en su sitio web.

    ```bash
    Signer #1 certificate DN: CN=GrapheneOS
    Signer #1 certificate SHA-256 digest: 6436b155b917c2f9a9ed1d15c4993a5968ffabc94947c13f2aeee14b7b27ed59
    Signer #1 certificate SHA-1 digest: 23e108677a2e1b1d6e6b056f3bb951df7ad5570c
    Signer #1 certificate MD5 digest: dbbcd0cac71bd6fa2102a0297c6e0dd3
    ```

## F-Droid

![Logo de F-Droid](../assets/images/android/f-droid.svg){ align=right width=120px }

==Solo recomendamos F-Droid como una forma de obtener aplicaciones que no se pueden obtener mediante los medios anteriores.== F-Droid a menudo se recomienda como alternativa a Google Play, particularmente dentro de la comunidad de privacidad. La opción de añadir repositorios de terceros y no estar confinado al jardín amurallado de Google ha llevado a su popularidad. F-Droid además tiene [compilaciones reproducibles](https://f-droid.org/en/docs/Reproducible_Builds) para algunas aplicaciones y está dedicado al software libre y de código abierto. Sin embargo, hay algunas desventajas relacionadas con la seguridad en cómo F-Droid compila, firma y entrega paquetes:

Debido a su proceso de compilar aplicaciones, las aplicaciones en el repositorio *oficial* de F-Droid a menudo se retrasan en las actualizaciones. Los mantenedores de F-Droid también reutilizan los ID de paquete mientras firman aplicaciones con sus propias claves, lo cual no es ideal ya que da al equipo de F-Droid la máxima confianza. Además, los requisitos para que una aplicación se incluya en el repositorio oficial de F-Droid son menos estrictos que otras tiendas de aplicaciones como Google Play, lo que significa que F-Droid tiende a alojar muchas más aplicaciones que son más antiguas, sin mantenimiento o que ya no cumplen con los [estándares de seguridad modernos](https://developer.android.com/google/play/requirements/target-sdk).

Otros repositorios populares de terceros para F-Droid como [IzzyOnDroid](https://apt.izzysoft.de/fdroid) alivian algunas de estas preocupaciones. El repositorio de IzzyOnDroid obtiene compilaciones directamente de forjas de código (GitHub, GitLab, etc.) y es lo más parecido a los propios repositorios de los desarrolladores. También ofrecen [compilaciones reproducibles](https://android.izzysoft.de/articles/named/iod-rbs-mirrors-clients) para cientos de aplicaciones y tienen desarrolladores que verifican la reproducibilidad de los APK firmados por los desarrolladores. Además, el equipo de IzzyOnDroid realiza [escaneos de seguridad adicionales](https://android.izzysoft.de/articles/named/iod-scan-apkchecks) de las aplicaciones alojadas en el repositorio, que usualmente resultan en [deliberaciones](https://github.com/gouravkhunger/QuotesApp/issues/22) entre ellos y los desarrolladores de aplicaciones hacia mejoras de privacidad en sus aplicaciones. Ten en cuenta que las aplicaciones pueden ser eliminadas del repositorio de IzzyOnDroid en [ciertas circunstancias](https://gitlab.com/IzzyOnDroid/repo#are-apps-removed-from-the-repo--and-when-does-that-happen).

Los repositorios de [F-Droid](https://f-droid.org/en/packages) e [IzzyOnDroid](https://apt.izzysoft.de/fdroid) albergan innumerables aplicaciones, por lo que pueden ser lugares útiles para buscar y descubrir aplicaciones de código abierto que luego puedes descargar a través de otros medios como la Play Store, Aurora Store, o obteniendo el APK directamente del desarrollador. Deberías usar tu buen juicio al buscar nuevas aplicaciones mediante este método, y estar atento a con qué frecuencia se actualiza la aplicación. Las aplicaciones desactualizadas pueden depender de bibliotecas no soportadas, entre otras cosas, planteando un riesgo potencial de seguridad.

<div class="admonition note" markdown>
<p class="admonition-title">F-Droid Basic</p>

En algunos casos raros, una aplicación puede estar disponible solo a través de F-Droid. Si realmente necesitas una aplicación así, recomendamos usar el cliente más nuevo [F-Droid Basic](https://f-droid.org/en/packages/org.fdroid.basic) en lugar de la aplicación original de F-Droid para obtenerla, ya que tiene un conjunto de características reducido (limitando la superficie de ataque).

</div>
