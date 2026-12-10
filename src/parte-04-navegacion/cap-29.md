---
fuente: "upstream/privacyguides.org/docs/browser-extensions.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Extensiones de navegador"
icon: material/puzzle-outline
descripcion: Estas extensiones de navegador pueden mejorar tu experiencia de navegación y proteger tu privacidad.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

En general, recomendamos mantener tus extensiones de navegador al mínimo para disminuir tu superficie de ataque. Tienen acceso privilegiado dentro de tu navegador, requieren que confíes en el desarrollador, pueden hacer que [destaques](https://es.wikipedia.org/wiki/Huella_digital#Huella_digital_del_navegador) y [debilitan](https://groups.google.com/a/chromium.org/g/chromium-extensions/c/0ei-UCHNm34/m/lDaXwQhzBAAJ) el aislamiento de sitios.

Sin embargo, algunas proporcionan funcionalidad que puede superar estas desventajas en ciertas situaciones, particularmente cuando se trata de [bloqueo de contenido](cap-03.md#programas-de-vigilancia-masiva).

No instales extensiones que no tengas una necesidad inmediata, o las que dupliquen la funcionalidad de tu navegador. Por ejemplo, los usuarios de [Brave](cap-27.md#brave) no necesitan instalar uBlock Origin, porque Brave Shields ya proporciona la misma funcionalidad.

## Bloqueadores de contenido

### uBlock Origin

<div class="admonition recommendation" markdown>

![Logo de uBlock Origin](assets/images/browsers/ublock_origin.svg){ align=right }

**uBlock Origin** es un popular bloqueador de contenido que podría ayudarte a bloquear anuncios, rastreadores y scripts de huella digital.

[:octicons-repo-16: Repositorio](https://github.com/gorhill/uBlock#readme){ .md-button .md-button--primary }
[:octicons-eye-16:](https://github.com/gorhill/uBlock/wiki/Privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/gorhill/uBlock/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/gorhill/uBlock){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-firefoxbrowser: Firefox](https://addons.mozilla.org/firefox/addon/ublock-origin)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/ublock-origin/odfafepnkmbhccpbejgmiehpchacaeak)
- [:fontawesome-brands-opera: Opera](https://addons.opera.com/en/extensions/details/ublock/)

</details>

</div>

Sugerimos seguir la [documentación del desarrollador](https://github.com/gorhill/uBlock/wiki/Blocking-mode) y elegir uno de los «modos». Las listas de filtros adicionales pueden afectar el rendimiento y [pueden aumentar la superficie de ataque](https://portswigger.net/research/ublock-i-exfiltrate-exploiting-ad-blockers-with-css).

Estas son algunas otras [listas de filtros](https://github.com/gorhill/uBlock/wiki/Dashboard:-Filter-lists) que puede que quieras considerar añadir:

- [x] Marca **Privacidad** > **Protección contra rastreo de URL de AdGuard**
- Añade [Actually Legitimate URL Shortener Tool](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/LegitimateURLShortener.txt)

### uBlock Origin Lite

uBlock Origin también tiene una versión «Lite» de su extensión, que ofrece un conjunto de funciones limitado en comparación con la extensión original. Sin embargo, tiene algunas ventajas distintas sobre su hermano mayor, por lo que puede que quieras considerarla si...

- ...no quieres conceder permisos completos de «leer/modificar datos del sitio web» a ninguna extensión (incluso una de confianza como uBlock Origin)
- ...quieres un bloqueador de contenido más eficiente en recursos (memoria/CPU)[^1]
- ...tu navegador solo admite extensiones Manifest V3. Este es el caso de Chrome[^2].

<div class="admonition recommendation" markdown>

![Logo de uBlock Origin Lite](assets/images/browsers/ublock_origin_lite.svg){ align=right }

**uBlock Origin Lite** es un bloqueador de contenido compatible con Manifest V3. En comparación con el *uBlock Origin* original, esta extensión no requiere permisos amplios de «leer/modificar datos» para funcionar, lo que reduce el riesgo de [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange } en tu navegador si se añade una regla maliciosa a una lista de filtros.

[:octicons-repo-16: Repositorio](https://github.com/uBlockOrigin/uBOL-home#readme){ .md-button .md-button--primary }
[:octicons-eye-16:](https://github.com/uBlockOrigin/uBOL-home/wiki/Privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://github.com/uBlockOrigin/uBOL-home/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/gorhill/uBlock/tree/master/platform/mv3){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googlechrome: Chrome](https://chrome.google.com/webstore/detail/ublock-origin-lite/ddkjiahejlhfcafbddmgiahcphecmpfh)
- [:fontawesome-brands-edge: Edge](https://microsoftedge.microsoft.com/addons/detail/cimighlppcgcoapaliogpjjdehbnofhn)
- [:simple-safari: Safari](https://apps.apple.com/app/id6745342698)

</details>

</div>

Solo recomendamos esta versión de uBlock Origin si nunca quieres añadir ninguna lista de filtros que no esté incluida por defecto, o necesitas opciones avanzadas como [filtrado dinámico](https://github.com/gorhill/ublock/wiki/dynamic-filtering:-quick-guide) y el registrador de red. Estas restricciones se deben a limitaciones en el diseño de Manifest V3, notablemente el límite estricto en el número de reglas de filtrado, y el hecho de que las extensiones generalmente no pueden obtener recursos remotos.[^3]

Esta versión ofrece tres niveles de bloqueo: «Básico» funciona sin requerir ningún privilegio especial para ver y modificar el contenido del sitio, mientras que los niveles «Óptimo» y «Completo» sí requieren ese permiso amplio, pero ofrecen una mejor experiencia de filtrado con reglas cosméticas adicionales e inyecciones de scriptlets.

Si estableces el modo de filtrado predeterminado en «Óptimo» o «Completo», la extensión solicitará acceso de lectura/modificación a **todos** los sitios web que visites. Sin embargo, también tienes la opción de cambiar el ajuste a «Óptimo» o «Completo» por **sitio** ajustando el deslizador en el panel emergente de la extensión en cualquier sitio dado. Al hacerlo, la extensión solicitará acceso de lectura/modificación solo a ese sitio. Por tanto, si quieres aprovechar la configuración «sin permisos» de uBlock Origin Lite, probablemente deberías dejar el ajuste predeterminado como «Básico» y solo ajustarlo más alto en los sitios donde ese nivel no sea adecuado.

uBlock Origin Lite solo recibe actualizaciones de listas de bloqueo siempre que la extensión se actualiza desde el mercado de extensiones de tu navegador, en lugar de bajo demanda. Google tiene un [proceso de revisión acelerado](https://developer.chrome.com/docs/webstore/skip-review) para actualizaciones de filtros, lo que significa que típicamente sigues recibiendo actualizaciones de listas de filtros tan frecuentemente como uBlock Origin Lite elija publicar una versión (históricamente cada 2-7 días). Sin embargo, solo las llamadas «[reglas seguras](https://developer.chrome.com/docs/extensions/reference/api/declarativeNetRequest#safe_rules)» se pueden actualizar, lo que puede limitar la frecuencia de actualización de las listas que usan técnicas avanzadas.

### AdGuard

Recomendamos [Safari](cap-28.md#safari-ios) para los usuarios de iOS, que desafortunadamente solo es compatible con uBlock Origin **Lite**. Afortunadamente, AdGuard proporciona una alternativa adecuada:

<div class="admonition recommendation" markdown>

![Logo de AdGuard](assets/images/browsers/adguard.svg){ align=right }

**AdGuard para iOS** es una extensión gratuita y de código abierto de bloqueo de contenido para Safari que usa la API nativa [Content Blocker](https://developer.apple.com/documentation/safariservices/creating_a_content_blocker).

[:octicons-home-16: Página principal](https://adguard.com/en/adguard-ios/overview.html){ .md-button .md-button--primary }
[:octicons-eye-16:](https://adguard.com/privacy/ios.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://kb.adguard.com/ios){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/AdguardTeam/AdguardForiOS){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-appstore: App Store](https://apps.apple.com/app/id1047223162)

</details>

</div>

Las listas de filtros adicionales ralentizan las cosas y pueden aumentar tu superficie de ataque, así que aplica solo lo que necesitas. AdGuard para iOS tiene algunas funciones premium; sin embargo, el bloqueo de contenido estándar de Safari es gratuito.

## Criterios

- No debe replicar la funcionalidad incorporada del navegador o del sistema operativo.
- Debe impactar directamente en la privacidad del usuario, es decir, no debe simplemente proporcionar información.

[^1]: uBlock Origin Lite *en sí* no consumirá recursos, porque usa APIs más nuevas que hacen que el navegador procese las listas de filtros de forma nativa, en lugar de ejecutar código JavaScript dentro de la extensión para manejar el filtrado. Sin embargo, esta ventaja de recursos es solo [teórica](https://github.com/uBlockOrigin/uBOL-home/wiki/Frequently-asked-questions-(FAQ)#is-ubol-more-efficient-cpu--and-memory-wise-than-ubo), porque es posible que el código de filtrado estándar de uBlock Origin sea más eficiente que el código de filtrado nativo de tu navegador. Esto aún no se ha probado comparativamente.

[^2]: [Brave](https://brave.com/blog/brave-shields-manifest-v3/) y [Opera](https://xcancel.com/Opera_Security/status/2066543496001888753) se han comprometido a mantener el soporte MV2 durante todo el tiempo que puedan.

[^3]: Esto está empezando a cambiar, ya que las extensiones MV3 ahora pueden solicitar usar scripts. Esto ha permitido a [AdGuard](https://adguard.com/en/blog/adguard-browser-extension-v5-2.html) proponer importar listas de filtros personalizadas por URL, en lugar de tener que pegar manualmente las reglas, como es el caso con uBOL.
