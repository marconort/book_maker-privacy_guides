---
fuente: "upstream/privacyguides.org/docs/activism/toolbox/tip-migrate-outside-the-surveillance-ecosystem.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
title: Migra fuera del ecosistema de vigilancia
description: Como activistas de la privacidad, es importante dar ejemplo y apoyar las herramientas y organizaciones con buenas prácticas de privacidad, alejándonos de las grandes tecnológicas.
icon: fontawesome/solid/arrow-right-from-bracket
cover: activism/banner-toolbox-tip-migrate.webp
---

<!--
SPDX-FileCopyrightText: 2026 MAGIC Privacy Guides Fund (Magic Grants)
SPDX-FileContributor: Em

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Como activistas de la privacidad, no solo es importante apoyar las herramientas y organizaciones con buenas prácticas de privacidad, sino también dar ejemplo cuando se trata de **alejarnos del ecosistema de vigilancia**. No podemos permitirnos comprometer nuestros principios simplemente por [comodidad](https://www.privacyguides.org/articles/2025/06/07/selling-surveillance-as-convenience/).

Por qué y cómo alejarse de las grandes tecnológicas y adoptar alternativas:

## El coste de usar grandes tecnológicas en nuestro trabajo de privacidad

Aunque usar las herramientas y plataformas convencionales más populares para nuestro trabajo pueda parecer eficiente al principio, puede haber un coste inmenso si estas herramientas y plataformas no están alineadas con nuestros valores de privacidad.

<style>
.emoji-list-a ol {
  list-style: big-tech;
}
@counter-style big-tech {
  system: cyclic;
  symbols: "👁️‍🗨️" "⚠️" "🚨" "⛔️" "💛";
  suffix: "  ";
}
</style>

<div class="emoji-list-a" markdown>

1. El primer inconveniente es que, al usar productos que son antitéticos a nuestros valores, estamos participando directamente en el sostenimiento de corporaciones contrarias a la privacidad y contribuyendo al [capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio).

2. El segundo inconveniente es que, simplemente al usar herramientas de grandes tecnológicas, estamos promoviendo indirectamente el uso de servicios que son horribles para la privacidad de todo el mundo.

3. El tercer inconveniente es que si usamos estas herramientas en nuestra acción y comunicaciones, entonces estamos poniendo en peligro los datos de otras personas que confían en nuestra experiencia para mantener sus datos a salvo. Podrían pensar: «Si este defensor de la privacidad me pide que rellene un formulario de Google, probablemente sea suficientemente seguro usar productos de Google para datos sensibles».

    Con un gran *conocimiento* viene una gran responsabilidad. Debemos proteger los datos que la gente comparte con nosotros, incluso más de lo que protegeríamos los nuestros propios.

4. El cuarto inconveniente es que, como activistas de la privacidad, exigir que otros usen herramientas que violan sus derechos de privacidad para comunicarse con nosotros puede dañar nuestra credibilidad, y tener un impacto negativo en toda la comunidad. Los observadores podrían pensar: «Si todos estos defensores de la privacidad usan grupos de Facebook, ¿por qué debería hacerles caso cuando me recomiendan que me vaya de Facebook?»

5. Finalmente, el quinto inconveniente es que necesitamos *dar ejemplo* y demostrar que **sí** es posible vivir una vida conectada sin usar tecnología invasiva para la privacidad.

    Porque un mundo mejor *sí* es posible de verdad, ahora mismo. Puede que no sea tan fácil y tan cómodo, pero sin duda es posible prosperar fuera del aparato de vigilancia de las grandes tecnológicas, especialmente para activistas de la privacidad y organizaciones de derechos digitales.

    Como dice el refrán: ==Si no somos nosotros, ¿quién? Si no es ahora, ¿cuándo?==

</div>

## Cómo migrar de herramientas perjudiciales para la privacidad y elegir mejores alternativas

<div class="admonition question inline end" markdown>
<p class="admonition-title">¿Cuál es la mejor herramienta?</p>

Para cada alternativa propuesta, siempre deberías considerar primero tu propio [modelo de amenazas](cap-02.md). Una herramienta puede ser ideal para una persona u organización, pero otra herramienta puede ser mejor para otra. Asegúrate de entender bien tu modelo de amenazas para elegir las herramientas que sean mejores para tu situación única.

</div>

Hay dos buenas noticias sobre esto:

- Primera, existen muchas alternativas maravillosas que ya existen para admitir todo tipo de tareas, y que preservarán tu privacidad y la privacidad de las personas con las que te comunicas.

- Segunda, ¡no tienes que hacerlo todo de golpe! Empieza tu proceso de migración poco a poco, pero sé persistente durante todo el año.

Aquí tienes una lista de soluciones alternativas que puedes empezar a adoptar para mejorar la privacidad de los datos en tu trabajo de defensa:

### Para personas y organizaciones

<style>
.emoji-list-b ul {
  list-style: tools-individuals;
}
@counter-style tools-individuals {
  system: fixed;
  symbols: "💬" "🧅" "📧" "📑" "☁️" "❓" "📆" "🗣️" "🍪" "🔇" "🤖" "💼" "📞" "🐘";
  suffix: "  ";
}
</style>

<div class="emoji-list-b" markdown>

- **[Comunicación por mensajería](cap-32.md):** Traslada tu comunicación por mensajes de texto, llamadas de audio y videollamadas a un mensajero seguro como Signal. Activa funciones como la opción de nombre de usuario de Signal, y los mensajes que desaparecen.

- **Comunicación por mensajería sensible:** Si tu modelo de amenazas requiere una solución entre pares que no necesite un número de teléfono y que transite por la [red Tor](https://www.privacyguides.org/articles/2025/04/30/in-praise-of-tor/), podrías querer usar una aplicación como [Cwtch](https://docs.cwtch.im/) o [Briar](cap-32.md#briar).

- **[Comunicación por correo electrónico](cap-14.md):** Migra a un servicio de correo electrónico respetuoso con la privacidad que ofrezca cifrado de extremo a extremo, como Proton Mail o Tuta. Asegúrate de informarte sobre las limitaciones de la privacidad del correo electrónico cuando uses el correo para comunicaciones sensibles.

    <section class="admonition success inline end" markdown>
    <p class="admonition-title">Divulgación y compatibilidad de los proveedores de servicios</p>

    Si usas tu propio nombre de dominio personalizado para las direcciones de correo electrónico, haz saber a las personas con las que te comunicas quién es tu proveedor de servicios.

    Así, sabrán que si usan un proveedor de servicios compatible, podrían beneficiarse de las protecciones de cifrado de extremo a extremo para el contenido de sus comunicaciones contigo sin necesidad de pasos adicionales.

    Por ejemplo, este es el caso al enviar correos desde una cuenta de Proton Mail a otra cuenta de Proton Mail, o desde una cuenta de Tuta Mail a otra cuenta de Tuta Mail.

    </section>

- **[Almacenamiento y compartición de documentos](cap-49.md):** Aléjate de los productos de Google invasivos para la privacidad para almacenar y compartir documentos. En su lugar, usa una solución cifrada de extremo a extremo como [CryptPad](https://www.privacyguides.org/articles/2025/02/07/cryptpad-review/) para tus documentos colaborativos y formularios. Proton Drive también ofrece documentos colaborativos con *Proton Docs* y *Sheets*.

- **[Almacenar archivos](cap-36.md):** Elige una solución de nube cifrada de extremo a extremo para almacenar y compartir archivos. Ten siempre en cuenta que si un proveedor de servicios en la nube no ofrece un cifrado de extremo a extremo sólido, entonces puede potencialmente acceder a cualquiera de tus archivos almacenados.

- **Encuestas:** Deja de usar productos como Google Forms para sondear a tu comunidad. En su lugar, elige una alternativa centrada en la privacidad como [CryptPad Form](https://www.privacyguides.org/articles/2025/02/07/cryptpad-review/#form) o [Framaforms](https://framaforms.org/abc/en/).

- **[Calendario en línea](cap-46.md):** Tu calendario en línea puede ser una fuente importante de datos sensibles. Además, podrías almacenar en él datos de otras personas, o usarlo para compartir enlaces de eventos con colaboradores. Es esencial asegurarte de usar una solución de protección de la privacidad para calendarios en línea y colaborativos.

- **Grupos y eventos:** Al organizar grupos o eventos, ten cuidado de elegir plataformas respetuosas con la privacidad y que no requieran que los participantes registren información personal. Ten en cuenta que si solo usas grupos de Facebook, estás contribuyendo a que la gente se quede en una plataforma invasiva para la privacidad. Si solo usas un grupo cerrado de Meetup, estás exigiendo a la gente que cree una cuenta y comparta sus datos sensibles para poder unirse. En su lugar, usa plataformas respetuosas con la privacidad como [Mobilizon](https://mobilizon.org/) o [LAUTI](https://lauti.org/) para grupos y eventos, [Discourse](https://www.discourse.org/) para foros, o simplemente usa tu propio sitio web para anunciar eventos presenciales.

- **Analítica web y cookies:** Si tienes un sitio web para tu organización o para tu defensa individual, asegúrate de eliminar de él cualquier [tecnología de rastreo](https://blog.mozilla.org/en/firefox/cross-site-tracking-lets-unpack-that/) que pudiera estar enviando los datos de tus visitantes a Google, Facebook u otras corporaciones publicitarias. No deberías necesitar un banner de cookies para tu sitio web, porque *tu sitio web no debería usar ninguna cookie no esencial*. Si realmente necesitas analítica web, intenta usar una alternativa respetuosa con la privacidad como [Umami](https://umami.is/) o [Plausible Analytics](https://plausible.io/).

- **Dispositivos inteligentes:** Tanto si te reúnes con otros defensores en casa como si organizas un evento, asegúrate de que el lugar esté libre de [dispositivos de vigilancia](https://www.privacyguides.org/articles/2025/03/10/the-privacy-of-others/#notify-guests-if-you-are-using-a-smart-speaker) de grandes tecnológicas que podrían olvidarse fácilmente. Esto puede incluir un timbre equipado con una cámara, un altavoz inteligente como Amazon Echo, Google Home o Google Nest, o cualquier otro dispositivo de grabación de audio o vídeo que esté encendido. Desenchufa físicamente cualquiera de estos dispositivos en el lugar *antes* de que lleguen los invitados. Si no puedes desenchufarlos, al menos proporciona una advertencia adecuada a cualquier invitado antes de que entre en el lugar y el dispositivo recopile sus datos de audio o vídeo.

- **Uso de IA:** Sé extremadamente cuidadoso si usas plataformas de IA. La mayoría de los productos de IA convencionales actuales enviarán al menos algunos datos o metadatos al servidor remoto de la empresa. Esto puede crear muchos problemas de privacidad, que van de leves a graves. Nunca uses estos productos para subir datos sobre otra persona sin su *consentimiento explícito previo*. Idealmente, abstente de usar cualquier herramienta de IA en tu trabajo de defensa por completo.

- **Datos de candidatos:** Si tu organización contrata a personas, sé consciente de cómo gestionas los datos de los candidatos. Intenta seleccionar soluciones respetuosas con la privacidad como la comunicación por correo electrónico en lugar de usar plataformas comerciales que pudieran compartir los datos de los candidatos con terceros. Solicita únicamente la información mínima requerida a los solicitantes, y elimina siempre todos los datos que ya no estés obligado a conservar tan pronto como ya no los necesites.

- **Disponibilidad:** Asegúrate de que tú o tu organización seáis accesibles fuera del ecosistema de las grandes tecnológicas. Si tu organización solo tiene una página de Facebook, entonces las personas sin cuenta de Facebook no pueden contactar contigo. Lo mismo ocurre con otras redes sociales comerciales. En su lugar, intenta confiar en un sitio web que controles tú mismo, o en una página de red social que puedas alojar tú mismo.

- **[Redes sociales](cap-33.md):** Aléjate de las plataformas comerciales de redes sociales. Las plataformas convencionales casi todas abusan de los datos de sus usuarios. Al mantener una cuenta allí, estás animando indirectamente a tus seguidores a quedarse también allí, perpetuando el abuso de la plataforma.

    Aunque puede que quieras mantener una presencia mínima para anunciar que ahora has trasladado tu actividad a una plataforma más respetuosa con la privacidad, deberías mantener tu participación allí al mínimo.

    En su lugar, migra tu trabajo de defensa a mejores redes sociales que no abusen de los datos de los usuarios, y anima a tus seguidores a migrar contigo. Elige y apoya una plataforma que esté más alineada con tus valores de privacidad, como [Mastodon](https://www.privacyguides.org/articles/2025/07/15/mastodon-privacy-and-security/) o cualquier otra aplicación de código abierto no comercial conectada al [Fediverso](https://blog.elenarossini.com/fediverse-video/).

</div>

## Más recursos

- [Alternativas a las grandes tecnológicas verificadas por nuestra comunidad (*Privacy Guides*)](../tools.md)

- [Alternativas tecnológicas europeas respetuosas con la privacidad (*Privacy Guides*)](https://www.privacyguides.org/articles/2025/03/19/private-european-alternatives/)

- [Artículos y consejos útiles para migrar fuera de las grandes tecnológicas (*The Opt Out Project*)](https://www.optoutproject.net/)

- [Más consejos sobre cómo mejorar tu privacidad si acabas de empezar (*Privacy Guides*)](https://www.privacyguides.org/articles/2025/07/24/privacy-is-like-broccoli/#tools-and-services-you-can-start-using)
