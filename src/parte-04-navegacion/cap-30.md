---
fuente: "upstream/privacyguides.org/docs/search-engines.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Motores de búsqueda recomendados: alternativas anónimas a Google"
titulo: "Motores de búsqueda"
icon: material/search-web
descripcion: Usa motores de búsqueda respetuosos con la privacidad que no construyen un perfil publicitario basado en tus búsquedas.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Usa un **motor de búsqueda** que no construya un perfil publicitario basado en tus búsquedas.

## Proveedores recomendados

Las recomendaciones aquí no recopilan información personal identificable (PII) según la política de privacidad de cada servicio. **No hay garantía** de que estas políticas de privacidad se cumplan.

Considera usar una [VPN](cap-17-anexo.md) o [Tor](cap-26.md) si tu modelo de amenazas requiere ocultar tu dirección IP al proveedor de búsqueda.

| Proveedor | Índice de búsqueda | Servicio oculto Tor | Registro / Política de privacidad | País de operación |
|---|---|---|---|---|
| [Brave Search](#brave-search) | [Independiente](https://brave.com/search-independence) | :material-check:{ .pg-green } | Anonimizado[^1] | Estados Unidos |
| [DuckDuckGo](#duckduckgo) | [Bing](https://help.duckduckgo.com/results/sources) | :material-check:{ .pg-green } | Anonimizado[^2] | Estados Unidos |
| [Startpage](#startpage) | [Google y Bing](https://support.startpage.com/hc/articles/4522435533844-What-is-the-relationship-between-Startpage-and-your-search-partners-like-Google-and-Microsoft-Bing) | :material-check:{ .pg-green } | Anonimizado[^3] | Países Bajos |

[^1]:
    Brave Search recopila métricas de uso agregadas, que incluyen el sistema operativo y el agente de usuario. Sin embargo, no recopilan PII. Para servir [resultados locales anónimos](https://search.brave.com/help/anonymous-local-results), las direcciones IP se procesan temporalmente, pero no se retienen.

    Brave Search: [*Aviso de privacidad de Brave Search*](https://search.brave.com/help/privacy-policy)
[^2]:
    DuckDuckGo **sí** registra tus búsquedas con fines de mejora del producto, pero no tu dirección IP ni ninguna otra PII.

    Política de privacidad de DuckDuckGo: [*No te rastreamos.*](https://duckduckgo.com/privacy)
[^3]:
    Startpage registra detalles como el sistema operativo, el agente de usuario y el idioma. No registran tu dirección IP, tus consultas de búsqueda ni otra PII.

    Nuestra Política de Privacidad: [*Cómo hemos implementado analíticas verdaderamente anónimas*](https://startpage.com/en/privacy-policy#section-4)

### Brave Search

<div class="admonition recommendation" markdown>

![Logo de Brave Search](assets/images/search-engines/brave-search.svg){ align=right }

**Brave Search** es un motor de búsqueda desarrollado por Brave. Incluye funciones únicas como [Discusiones](https://search.brave.com/help/discussions), que destaca resultados centrados en conversaciones como publicaciones de foros.

Brave Search es el motor de búsqueda predeterminado del [Navegador Brave](cap-27.md#brave).

[:octicons-home-16: Página principal](https://search.brave.com){ .md-button .md-button--primary }
[:simple-torbrowser:](https://search.brave4u7jddbv7cyviptqjc7jusxh72uik7zt6adtckl5f4nwy2v72qd.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://search.brave.com/help/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://search.brave.com/help){ .card-link title="Documentación" }

</div>

Recomendamos desactivar las [Métricas de uso anónimas](https://search.brave.com/help/usage-metrics) ya que está habilitada por defecto y se puede desactivar dentro de los ajustes.

### DuckDuckGo

<div class="admonition recommendation" markdown>

![Logo de DuckDuckGo](assets/images/search-engines/duckduckgo.svg){ align=right }

**DuckDuckGo** es una de las opciones de motor de búsqueda privada más convencionales. Las características notables de búsqueda de DuckDuckGo incluyen los [bangs](https://duckduckgo.com/bang) y una variedad de [respuestas instantáneas](https://help.duckduckgo.com/duckduckgo-help-pages/features/instant-answers-and-other-features). El motor de búsqueda usa numerosas [fuentes](https://help.duckduckgo.com/results/sources) además de Bing para respuestas instantáneas y otros resultados no principales.

DuckDuckGo es el motor de búsqueda predeterminado del [Navegador Tor](cap-26.md#navegador-tor) y es una de las pocas opciones disponibles en el navegador [Safari](cap-28.md#safari-ios) de Apple.

[:octicons-home-16: Página principal](https://duckduckgo.com){ .md-button .md-button--primary }
[:simple-torbrowser:](https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://duckduckgo.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://help.duckduckgo.com){ .card-link title="Documentación" }

</div>

DuckDuckGo ofrece otras [dos versiones](https://help.duckduckgo.com/features/non-javascript) de su motor de búsqueda, ambas las cuales no requieren JavaScript. Estas versiones carecen de funciones, sin embargo. Estas versiones también se pueden usar junto con su dirección oculta de Tor añadiendo [/lite](https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/lite) o [/html](https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/html) para la versión respectiva.

### Startpage

<div class="admonition recommendation" markdown>

![Logo de Startpage](assets/images/search-engines/startpage.svg#only-light){ align=right }
![Logo de Startpage](assets/images/search-engines/startpage-dark.svg#only-dark){ align=right }

**Startpage** es un motor de búsqueda privado. Una de las funciones únicas de Startpage es la [Vista Anónima](https://startpage.com/en/anonymous-view), que hace esfuerzos por estandarizar la actividad del usuario para hacer más difícil ser identificado de forma única. La función puede ser útil para ocultar [algunas](https://support.startpage.com/hc/articles/4455540212116-The-Anonymous-View-Proxy-technical-details) propiedades de red y de navegador. A pesar del nombre, la función no debe usarse para el anonimato. Si buscas anonimato, usa el [Navegador Tor](cap-26.md#navegador-tor) en su lugar.

[:octicons-home-16: Página principal](https://startpage.com){ .md-button .md-button--primary }
[:simple-torbrowser:](http://startpagel6srwcjlue4zgq3zevrujfaow726kjytqbbjyrswwmjzcqd.onion){ .card-link title="Servicio Onion" }
[:octicons-eye-16:](https://startpage.com/en/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://support.startpage.com/hc/categories/4481917470356-Startpage-Search-Engine){ .card-link title="Documentación" }

</div>

El accionista mayoritario de Startpage es System1, que es una empresa de tecnología publicitaria. No creemos que eso sea un problema ya que tienen una [política de privacidad](https://system1.com/terms/privacy-policy) distintamente separada. El equipo de Privacy Guides contactó con Startpage [en 2020](https://www.privacyguides.org/articles/2020/05/03/relisting-startpage/) para aclarar cualquier preocupación con la considerable inversión de System1 en el servicio, y quedamos satisfechos con las respuestas que recibimos.

Startpage anteriormente imponía limitaciones a los usuarios de VPN y [Tor](cap-26.md), pero recientemente crearon un [servicio oculto Tor oficial](https://support.startpage.com/hc/en-us/articles/24786602537364-Startpage-s-Tor-onion-service), y desde abril de 2024 ya no hemos notado obstáculos adicionales para los usuarios de Tor o [VPN](cap-17-anexo.md).

## Metabuscadores

Un [metabuscador](https://es.wikipedia.org/wiki/Metabuscador) agrega los resultados de otros motores de búsqueda, como los recomendados anteriormente, sin almacenar ninguna información por sí mismo.

### SearXNG

<div class="admonition recommendation" markdown>

![Logo de SearXNG](assets/images/search-engines/searxng.svg){ align=right }

**SearXNG** es un motor de metabúsqueda de código abierto y autoalojable. Es un fork activamente mantenido de [SearX](https://github.com/searx/searx).

[:octicons-home-16: Página principal](https://searxng.org){ .md-button .md-button--primary }
[:octicons-server-16:](https://searx.space){ .card-link title="Instancias públicas" }
[:octicons-code-16:](https://github.com/searxng/searxng){ .card-link title="Código fuente" }

</div>

SearXNG es un proxy entre tú y los motores de búsqueda de los que agrega resultados. Tus consultas de búsqueda seguirán enviándose a los motores de búsqueda de los que SearXNG obtiene sus resultados.

Al autoalojar, es importante que haya otras personas usando tu instancia para que las consultas se mezclen. Deberías tener cuidado con dónde y cómo estás alojando SearXNG, ya que las personas que buscan contenido ilegal en tu instancia podrían atraer atención no deseada de las autoridades.

Cuando uses una instancia de SearXNG, asegúrate de leer su política de privacidad. Dado que las instancias de SearXNG pueden ser modificadas por sus propietarios, no necesariamente reflejan su política de privacidad. Algunas instancias se ejecutan como un servicio oculto de Tor, lo que puede otorgar cierta privacidad siempre que tus consultas de búsqueda no contengan PII.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- No debe recopilar PII según su política de privacidad.
- No debe requerir que los usuarios creen una cuenta con ellos.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Debería estar basado en software de código abierto.
- No debería bloquear las direcciones IP de los nodos de salida de Tor.
