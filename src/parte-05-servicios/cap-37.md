---
fuente: "upstream/privacyguides.org/docs/data-broker-removals.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Servicios de eliminación de datos"
icon: material/database-off
descripcion: Nuestros métodos recomendados para eliminar tu información personal de corredores de datos y sitios de búsqueda de personas.
---

<!--
SPDX-FileCopyrightText: 2024-2026 Jonah Aragon
SPDX-FileCopyrightText: 2024-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-search: Exposición pública](cap-03.md#limitar-la-informacion-publica){ .pg-green }

Los «sitios de búsqueda de personas» operados por corredores de datos representan un inmenso riesgo para la privacidad de la mayoría de los estadounidenses. Para muchos, información personal sensible como tu dirección, número de teléfono, correo electrónico y edad está a una simple búsqueda en internet. Si bien desafortunadamente no hay regulación federal vigente para proteger tus datos, muchas de estas empresas eliminarán tu información de sus bases de datos *públicas* bajo solicitud.

:flag_us: **Nota:** Muchas de estas herramientas solo están disponibles en Estados Unidos, y los corredores de datos que recopilan, comparten y venden información de registros públicos y otros recursos es en gran medida un problema centrado en EE. UU. En muchas otras regiones, tus datos ya están protegidos mediante regulaciones como el RGPD. Siempre abogaremos por protecciones de privacidad igualmente sólidas en Estados Unidos, pero quienes se ven afectados hoy aún pueden beneficiarse de estas soluciones «parche».

Contra-intuitivamente, eliminar tus datos personales de estos sitios de internet generalmente requiere *proporcionar* a estas empresas tus datos personales para que cumplan con la solicitud. Desafortunadamente, en la mayoría de los casos sigue valiendo la pena hacerlo para minimizar la cantidad de datos personales sobre ti que son públicamente accesibles.

<div class="admonition example" markdown>
<p class="admonition-title">¡Pruébalo!</p>

Usa tu [motor de búsqueda](cap-30.md) favorito para ver si tus datos se exponen trivialmente buscando tu nombre entre comillas, más tu ubicación general. Por ejemplo, busca `"Jane Smith" Chicago IL`. En muchos casos, puede que encuentres que tu información personal constituye muchos de los primeros resultados. Incluso si los resultados sobre ti no están fácilmente disponibles, aún puedes verte afectado. La lista de corredores de datos vinculada a continuación proporcionará más lugares para comprobar si tus datos están en alguna base de datos pública.

</div>

## Exclusiones manuales <small>Gratis</small>

La forma más rápida, efectiva y más privada de eliminarte de los sitios de búsqueda de personas es enviar solicitudes de exclusión manuales a cada sitio. Esto puede *parecer* una tarea desalentadora, porque hay cientos de sitios de búsqueda de personas, pero la realidad es que la gran mayoría de estos sitios son operados por un pequeño puñado de empresas.

Deberías buscar primero tu información en estos sitios, y enviar una solicitud de exclusión si se encuentra tu información. Eliminar tus datos de estos proveedores típicamente elimina tus datos de muchos sitios más pequeños al mismo tiempo.

- Advanced Background Checks ([Buscar](https://advancedbackgroundchecks.com), [Excluir](https://www.advancedbackgroundchecks.com/opt-out))
- BeenVerified ([Buscar](https://beenverified.com/app/optout/search), [Excluir](https://beenverified.com/app/optout/address-search))
- CheckPeople ([Buscar](https://checkpeople.com/do-not-sell-info), selecciona *Eliminar registro* para excluirte)
- InfoTracer ([Buscar](https://infotracer.com), [Excluir](https://infotracer.com/optout))
- Intelius ([Buscar](https://intelius.com), [Excluir](https://suppression.peopleconnect.us/login))
- Spokeo ([Buscar](https://spokeo.com/search), [Excluir](https://spokeo.com/optout))
- That's Them ([Buscar](https://thatsthem.com), [Excluir](https://thatsthem.com/optout))
- USPhonebook ([Buscar y excluir](https://usphonebook.com/opt-out))
- Whitepages ([Buscar](https://whitepages.com), [Excluir](https://whitepages.com/suppression_requests))

<div class="admonition tip" markdown>
<p class="admonition-title">Un consejo sobre la estrategia de exclusión</p>

Asegúrate de evitar quemarte o sentirte abrumado con este proceso. A menos que estés en peligro inmediato, puedes tomar descansos y evitar hacerlos todos a la vez.[^1]

Una estrategia podría ser mirar un único sitio web de la lista anterior cada semana, empezando desde arriba. La siguiente semana pasas al siguiente sitio web de la lista, y así sucesivamente. Cuando llegues al final de la lista, puedes empezar de nuevo desde el principio.

Esto te establece en un buen calendario para revisar de nuevo cada sitio web aproximadamente cada 3-4 meses, y descompone el proceso en tareas simples de 5 minutos que puedes añadir fácilmente a tu rutina semanal.

</div>

Una vez que hayas optado por excluirte de todos estos sitios por primera vez, es mejor esperar una semana o dos para que las solicitudes se propaguen a todos sus sitios. Entonces, puedes empezar a buscar y excluirte de cualquier sitio restante que encuentres. Puede ser una buena idea usar un rastreador web como la herramienta [*Resultados sobre ti* de Google](#resultados-sobre-ti-de-google-gratis) para ayudar a encontrar cualquier dato que permanezca en internet.

De lo contrario, la periodista de privacidad Yael Grauer ha compilado una excelente lista de sitios de corredores de datos con enlaces directos a sus herramientas de búsqueda y páginas de exclusión. Puedes tomarte un tiempo para revisar cada sitio para determinar si tienen tu información, y eliminarla:

[:simple-github: Lista Big Ass de exclusión de corredores de datos](https://github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List){ .md-button }

Si no usas un escáner automático para encontrar resultados sobre ti, considera establecer un recordatorio para rehacer este proceso cada 3, 6 o 12 meses dependiendo de tu nivel de riesgo y la cantidad de datos personales que tengas ahí fuera. Desafortunadamente, es común que tus datos reaparezcan con el tiempo o aparezcan en sitios de búsqueda de personas nuevos incluso después de excluirte.

## EasyOptOuts <small>De pago</small>

<div class="admonition recommendation" markdown>

![Logo de EasyOptOuts](assets/images/data-broker-removals/easyoptouts.svg){ align=right }

**EasyOptOuts** es un servicio de 20 $/año que buscará una serie de diferentes sitios de corredores de datos y enviará automáticamente solicitudes de exclusión en tu nombre. Realizarán el primer proceso de búsqueda y eliminación inmediatamente, y luego repetirán el proceso cada 4 meses en caso de que tus datos aparezcan en nuevos sitios con el tiempo.

[:octicons-home-16: Página principal](https://easyoptouts.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://easyoptouts.com/privacy){ .card-link title="Política de privacidad" }

</div>

Algunos sitios web compatibles con EasyOptOuts son públicamente buscables. En esos casos, EasyOptOuts realizará una búsqueda y solo enviará una solicitud de exclusión si tus datos personales ya se encuentran, para evitar enviar tus datos en una solicitud de exclusión a sitios que ya no los tenían. Sin embargo, admiten algunos sitios que no son públicamente buscables, y en esos casos tus datos se les enviarán en una solicitud de exclusión de todos modos, por si acaso estás en sus bases de datos privadas.

Nuestras [pruebas](https://www.privacyguides.org/articles/2025/02/03/easyoptouts-review) indican que EasyOptOuts proporciona el mejor valor de cualquier servicio de eliminación de datos que hemos probado, con un precio muy asequible y alta efectividad. Hallazgos independientes de [Consumer Reports](https://discuss.privacyguides.net/t/consumer-reports-evaluating-people-search-site-removal-services/19948) también indican que EasyOptOuts es uno de los servicios de eliminación de datos con mejor rendimiento.

<div class="admonition failure" markdown>
<p class="admonition-title">Sitios de alta prioridad no compatibles con EasyOptOuts</p>

EasyOptOuts no cubre los siguientes sitios que consideramos de «alta prioridad», por lo que aún deberías excluirte manualmente de:

- Intelius ([Buscar](https://intelius.com), [Excluir](https://suppression.peopleconnect.us/login))

</div>

## *Resultados sobre ti* de Google <small>Gratis</small>

<div class="admonition warning" markdown>
<p class="admonition-title">Google es en sí mismo un recolector de datos</p>

Este método requerirá que envíes tu información personal a Google para que monitoricen periódicamente sus resultados de búsqueda. Google afirma no usar la información proporcionada a esta herramienta para «personalizar tus experiencias» en otros productos de Google.

Aunque Google no es un corredor de datos *per se*, ya que no venden ni comparten tus datos con partes externas, algunos pueden encontrar inaceptable esta relación. Siempre deberías decidir si los beneficios de esta herramienta superan los inconvenientes para tu situación individual.

</div>

<div class="admonition recommendation" markdown>

![Logo de Google](assets/images/data-broker-removals/google.svg){ align=right }

**Resultados sobre ti** es una herramienta gratuita que te ayuda a descubrir si tu información de contacto personal, incluyendo tu dirección postal, número de teléfono y dirección de correo electrónico, aparece en los resultados de búsqueda de Google. Si se encuentra cualquier información personal, puedes solicitar su eliminación.

[:octicons-globe-16: Abrir herramienta web](https://myactivity.google.com/results-about-you){ .md-button .md-button--primary }
[:octicons-info-16:](https://support.google.com/websearch/answer/12719076){ .card-link title="Documentación" }

</div>

En muchos casos, una búsqueda en Google es el primer lugar donde un posible acosador o abusador buscaría para encontrar tu información personal, lo que podría hacer que usarla valga la pena. Sin embargo, esta herramienta no elimina tu información de los propios sitios web descubiertos, solo de sus listados en Google. Aún deberías considerar excluirte manualmente de los resultados que se descubran, o usar otro servicio que te excluya automáticamente de esos sitios directamente.

Puedes añadir hasta 3 direcciones, 3 números de teléfono y 3 direcciones de correo electrónico a tu cuenta de Google para monitorizar. El servicio solo está disponible en mercados seleccionados (inicialmente EE. UU. y Reino Unido) para usuarios mayores de 18 años.

Cuando si se encuentran resultados, estarán disponibles para revisión en esta herramienta web. También puedes recibir opcionalmente una notificación por correo electrónico entregada a la dirección de Gmail de la cuenta que te avisa cuando se encuentran nuevos resultados. Entonces podrás hacer clic en **Solicitar eliminación** en cada listado descubierto, y Google revisará la solicitud.

En nuestras pruebas, esta herramienta funcionó para eliminar de forma fiable los sitios de búsqueda de personas de los resultados de búsqueda de Google, pero no fue efectiva contra sitios web que mostraban información de *registro empresarial*, incluso si usaste tu dirección personal para registrar una empresa, ni tampoco fue efectiva contra perfiles de redes sociales.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir un servicio de eliminación de datos, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

Nuestras selecciones de servicios de eliminación se basan principalmente en pruebas profesionales independientes de terceros como se indica en las secciones anteriores, nuestras propias pruebas internas, y reseñas agregadas de nuestra comunidad.

- No debe ser un servicio de marca blanca o revendedor de otro proveedor.
- No debe estar afiliado a la industria de corredores de datos ni comprar publicidad en sitios de búsqueda de personas.
- Solo debe usar tus datos personales para los fines de excluirte de las bases de datos de corredores de datos y sitios de búsqueda de personas.

[^1]: Si *estás* inmediatamente amenazado por acosadores u otras amenazas, deberías considerar encarecidamente una herramienta automatizada como [EasyOptOuts](#easyoptouts-de-pago), al menos para la «limpieza» inicial. Cuando las cosas sean más manejables en el futuro puedes volver al proceso manual. Por supuesto, en una situación peligrosa tu primera prioridad siempre debería ser buscar ayuda profesional [de la policía](https://onlineharassmentfieldmanual.pen.org/involving-law-enforcement) u otros antes de abordarlo por tu cuenta.
