---
fuente: "upstream/privacyguides.org/docs/basics/threat-modeling.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Modelado de amenazas: el primer paso en tu camino hacia la privacidad"
titulo: "Modelado de amenazas"
icon: 'material/target-account'
descripcion: Equilibrar seguridad, privacidad y usabilidad es una de las primeras y más difíciles tareas a las que te enfrentarás en tu camino hacia la privacidad.
---

<!--
SPDX-FileCopyrightText: 2020-2026 Jonah Aragon
SPDX-FileCopyrightText: 2020-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Equilibrar seguridad, privacidad y usabilidad es una de las primeras y más difíciles tareas a las que te enfrentarás en tu camino hacia la privacidad. Todo es una compensación: cuanto más segura es una cosa, más restrictiva o incómoda suele ser, etc. A menudo, la gente descubre que el problema con las herramientas que ve recomendadas es que simplemente son demasiado difíciles de empezar a usar.

Si quisieras usar las herramientas **más** seguras disponibles, tendrías que sacrificar *mucho* en usabilidad. Y, aun así, ==nada es nunca totalmente seguro.== Hay seguridad **alta**, pero nunca seguridad **plena**. Por eso los modelos de amenazas son importantes.

**Entonces, ¿qué son exactamente estos modelos de amenazas?**

==Un modelo de amenazas es una lista de las amenazas más probables para tus esfuerzos de seguridad y privacidad.== Dado que es imposible protegerte contra **todos** los ataques (ni atacantes), deberías centrarte en las amenazas **más probables**. En seguridad informática, una amenaza es un evento que podría socavar tus esfuerzos por mantener la privacidad y la seguridad.

Centrarte en las amenazas que te importan reduce tu forma de pensar sobre la protección que necesitas, para que puedas elegir las herramientas adecuadas para el trabajo.

## Crear tu modelo de amenazas

Para identificar qué podría ocurrir con las cosas que valoras y determinar de quién necesitas protegerlas, deberías responder a estas cinco preguntas:

1. ¿Qué quiero proteger?
2. ¿De quién quiero protegerlo?
3. ¿Qué probabilidad hay de que necesite protegerlo?
4. ¿De qué gravedad son las consecuencias si fallo?
5. ¿Cuántas molestias estoy dispuesto a soportar para intentar prevenir las consecuencias potenciales?

### ¿Qué quiero proteger?

Un «activo» es algo que valoras y quieres proteger. En el contexto de la seguridad digital, ==un activo suele ser algún tipo de información.== Por ejemplo, tus correos electrónicos, listas de contactos, mensajes instantáneos, ubicación y archivos son todos activos posibles. Tus propios dispositivos también pueden ser activos.

*Haz una lista de tus activos: datos que guardas, dónde se guardan, quién tiene acceso a ellos y qué impide que otros accedan a ellos.*

### ¿De quién quiero protegerlo?

Para responder a esta pregunta, es importante identificar quién podría querer atacarte a ti o a tu información. ==Una persona o entidad que supone una amenaza para tus activos es un «adversario».== Ejemplos de adversarios potenciales son tu jefe, tu expareja, tu competencia empresarial, tu gobierno o un pirata informático en una red pública.

*Haz una lista de tus adversarios o de quienes podrían querer hacerse con tus activos. Tu lista puede incluir individuos, una agencia gubernamental o corporaciones.*

Dependiendo de quiénes sean tus adversarios, esta lista podría ser algo que quieras destruir después de haber terminado de desarrollar tu modelo de amenazas.

### ¿Qué probabilidad hay de que necesite protegerlo?

==El riesgo es la probabilidad de que una amenaza concreta contra un activo concreto llegue a producirse.== Va de la mano de la capacidad. Mientras que tu operador de telefonía móvil tiene la capacidad de acceder a todos tus datos, el riesgo de que publiquen tus datos privados en internet para dañar tu reputación es bajo.

Es importante distinguir entre lo que podría ocurrir y la probabilidad de que ocurra. Por ejemplo, existe la amenaza de que tu edificio se derrumbe, pero el riesgo de que esto ocurra es mucho mayor en San Francisco (donde los terremotos son frecuentes) que en Estocolmo (donde no lo son).

Evaluar los riesgos es un proceso personal y subjetivo. Mucha gente considera inaceptables ciertas amenazas, sin importar la probabilidad de que ocurran, porque la mera presencia de la amenaza no vale el coste. En otros casos, la gente ignora riesgos altos porque no ve la amenaza como un problema.

*Escribe qué amenazas vas a tomarte en serio y cuáles pueden ser demasiado raras o demasiado inofensivas (o demasiado difíciles de combatir) como para preocuparte por ellas.*

### ¿De qué gravedad son las consecuencias si fallo?

Hay muchas formas en que un adversario podría obtener acceso a tus datos. Por ejemplo, un adversario puede leer tus comunicaciones privadas mientras pasan por la red, o puede eliminar o corromper tus datos.

==Los motivos de los adversarios difieren enormemente, al igual que sus tácticas.== Un gobierno que intenta impedir la difusión de un vídeo que muestra violencia policial puede contentarse con simplemente eliminar o reducir la disponibilidad de ese vídeo. En cambio, un oponente político puede desear obtener acceso a contenido secreto y publicar ese contenido sin que tú lo sepas.

La planificación de la seguridad implica comprender qué gravedad podrían tener las consecuencias si un adversario consigue acceder a uno de tus activos. Para determinar esto, deberías considerar la capacidad de tu adversario. Por ejemplo, tu operador de telefonía móvil tiene acceso a todos tus registros telefónicos. Un pirata informático en una red Wi-Fi abierta puede acceder a tus comunicaciones no cifradas. Tu gobierno podría tener capacidades más potentes.

*Escribe lo que tu adversario podría querer hacer con tus datos privados.*

### ¿Cuántas molestias estoy dispuesto a soportar para intentar prevenir las consecuencias potenciales?

==No existe una opción perfecta para la seguridad.== No todo el mundo tiene las mismas prioridades, preocupaciones o acceso a recursos. Tu evaluación de riesgos te permitirá planificar la estrategia adecuada para ti, equilibrando comodidad, coste y privacidad.

Por ejemplo, un abogado que representa a un cliente en un caso de seguridad nacional puede estar dispuesto a llegar más lejos para proteger las comunicaciones sobre ese caso, como utilizando correo electrónico cifrado, que una madre que envía regularmente a su hija vídeos divertidos de gatos por correo electrónico.

*Escribe qué opciones tienes disponibles para ayudarte a mitigar tus amenazas únicas. Anota si tienes alguna limitación financiera, técnica o social.*

### Pruébalo tú mismo: proteger tus pertenencias

Estas preguntas pueden aplicarse a una amplia variedad de situaciones, en línea y fuera de línea. Como demostración genérica de cómo funcionan estas preguntas, vamos a elaborar un plan para mantener segura tu casa y tus pertenencias.

**¿Qué quieres proteger? (O, *¿qué tienes que merezca la pena proteger?*)**

:   Tus activos podrían incluir joyas, aparatos electrónicos, documentos importantes o fotos.

**¿De quién quieres protegerlo?**

:   Tus adversarios podrían incluir ladrones, compañeros de piso o invitados.

**¿Qué probabilidad hay de que necesites protegerlo?**

:   ¿Tu barrio tiene antecedentes de robos? ¿Qué fiabilidad tienen tus compañeros de piso o invitados? ¿Cuáles son las capacidades de tus adversarios? ¿Cuáles son los riesgos que deberías considerar?

**¿De qué gravedad son las consecuencias si fallas?**

:   ¿Tienes algo en tu casa que no puedas reemplazar? ¿Tienes tiempo o dinero para reemplazar esas cosas? ¿Tienes un seguro que cubra los bienes robados de tu hogar?

**¿Cuántas molestias estás dispuesto a soportar para prevenir estas consecuencias?**

:   ¿Estás dispuesto a comprar una caja fuerte para documentos sensibles? ¿Puedes permitirte comprar una cerradura de alta calidad? ¿Tienes tiempo para abrir una caja de seguridad en tu banco local y guardar allí tus objetos de valor?

Solo cuando te hayas hecho estas preguntas estarás en posición de evaluar qué medidas tomar. Si tus pertenencias son valiosas, pero la probabilidad de un allanamiento es baja, entonces puede que no quieras invertir demasiado dinero en una cerradura. Pero, si la probabilidad de un allanamiento es alta, querrás conseguir la mejor cerradura del mercado y considerar añadir un sistema de seguridad.

Elaborar un plan de seguridad te ayudará a comprender las amenazas que son únicas para ti y a evaluar tus activos, tus adversarios y las capacidades de tus adversarios, junto con la probabilidad de los riesgos a los que te enfrentas.

## Lecturas adicionales

Para las personas que buscan aumentar su privacidad y seguridad en línea, hemos recopilado una lista de amenazas comunes a las que se enfrentan nuestros visitantes u objetivos que tienen nuestros visitantes, para darte algo de inspiración y demostrar la base de nuestras recomendaciones.

- [Objetivos y amenazas comunes :material-arrow-right-drop-circle:](cap-03.md)

## Fuentes

- [EFF Surveillance Self Defense: Your Security Plan](https://ssd.eff.org/en/module/your-security-plan)
