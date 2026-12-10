---
fuente: "upstream/privacyguides.org/docs/cryptocurrency.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Blockchains de criptomonedas privadas"
descripcion: A diferencia de la mayoría de las criptomonedas, estas proporcionan privacidad de transacciones por defecto. Monero es nuestra mejor opción para ofuscar la información de transacciones.
titulo: "Criptomonedas"
icon: material/bank-circle
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-eye-outline: Vigilancia masiva](cap-03.md#programas-de-vigilancia-masiva){ .pg-blue }
- [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }

Hacer pagos en línea es uno de los mayores desafíos para la privacidad. Estas criptomonedas proporcionan privacidad de transacciones por defecto (algo que **no** está garantizado por la mayoría de las criptomonedas), siempre que tengas una buena comprensión de cómo hacer pagos privados de manera efectiva. Te animamos encarecidamente a leer primero nuestro artículo de visión general sobre pagos antes de realizar cualquier compra:

[Realizar pagos privados :material-arrow-right-drop-circle:](cap-43.md){ .md-button }

<div class="admonition danger" markdown>
<p class="admonition-title">Peligro</p>

Muchos, si no la mayoría, de los proyectos de criptomonedas son estafas. Haz transacciones cuidadosamente solo con proyectos en los que confíes.

</div>

## Monero

<div class="admonition recommendation" markdown>

![Logo de Monero](assets/images/cryptocurrency/monero.svg){ align=right }

**Monero** usa una blockchain con tecnologías de mejora de la privacidad que ofuscan las transacciones para lograr [:material-incognito: anonimato](cap-03.md#anonimato-frente-a-privacidad){ .pg-purple }. Cada transacción de Monero oculta la cantidad de la transacción, las direcciones de envío y recepción, y el origen de los fondos sin ningún obstáculo que superar, lo que la convierte en una opción ideal para los novatos en criptomonedas.

[:octicons-home-16: Página principal](https://getmonero.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://getmonero.org/resources/user-guides){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/monero-project/monero){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://getmonero.org/get-started/contributing){ .card-link title="Contribuir" }

</details>

</div>

Con Monero, los observadores externos no pueden descifrar las direcciones que comercian Monero, las cantidades de transacciones, los saldos de direcciones, ni los historiales de transacciones.

<details class="info" markdown>
<summary>Resiliencia de Monero frente a la vigilancia masiva</summary>

En agosto de 2021, CipherTrace [anunció](https://web.archive.org/web/20240223224846/https://ciphertrace.com/enhanced-monero-tracing) capacidades mejoradas de rastreo de Monero para agencias gubernamentales. Las publicaciones públicas muestran que la Financial Crimes Enforcement Network del Departamento del Tesoro de EE. UU. [licenció](https://sam.gov/opp/d12cbe9afbb94ca68006d0f006d355ac/view) el «Módulo Monero» de CipherTrace a finales de 2022.

La privacidad del gráfico de transacciones de Monero está limitada por sus firmas de anillo relativamente pequeñas, especialmente contra ataques dirigidos. Las características de privacidad de Monero también han sido [cuestionadas](https://web.archive.org/web/20180331203053/https://wired.com/story/monero-privacy) por algunos investigadores de seguridad, y se han encontrado y parcheado una serie de vulnerabilidades graves en el pasado, por lo que las afirmaciones hechas por organizaciones como CipherTrace no están fuera de lugar. Si bien es poco probable que existan herramientas de vigilancia masiva de Monero como las que existen para Bitcoin y otras, es seguro que las herramientas de rastreo ayudan con investigaciones dirigidas.

En última instancia, Monero es el candidato más fuerte para una criptomoneda amigable con la privacidad, pero sus afirmaciones de privacidad **no** han sido probadas definitivamente de una forma u otra. Se necesita más tiempo e investigación para evaluar si Monero es lo suficientemente resiliente a los ataques para proporcionar siempre una privacidad adecuada.

</details>

### Carteras (wallets) de Monero

Para una privacidad óptima, asegúrate de usar una cartera de autocustodia donde la [clave de visualización](https://getmonero.org/resources/moneropedia/viewkey.html) permanezca en el dispositivo. Esto significa que solo tú tendrás la capacidad de gastar tus fondos y ver las transacciones entrantes y salientes. Si usas una cartera custodial, el proveedor puede ver **todo** lo que haces; si usas una cartera «ligera» donde el proveedor retiene tu clave de visualización, el proveedor puede ver casi todo lo que haces (pero no gastar tus fondos). Algunas carteras de autocustodia donde la clave de visualización no sale de tu dispositivo incluyen:

- [Cliente oficial de Monero](https://getmonero.org/downloads) (Escritorio)
- [Cake Wallet](https://cakewallet.com) (iOS, Android, Escritorio)
    - Cake Wallet admite múltiples criptomonedas. Una versión solo de Monero de Cake Wallet para iOS y Android está disponible en [Monero.com](https://monero.com).
- [Feather Wallet](https://featherwallet.org) (Escritorio)
- [Monerujo](https://monerujo.io) (Android)

### Nodos de Monero

Para una privacidad máxima (incluso con una cartera de autocustodia), deberías ejecutar tu propio nodo de Monero llamado el [demonio de Monero](https://docs.getmonero.org/interacting/monerod-reference), que está incluido en la [cartera CLI](https://getmonero.org/downloads/#cli). Usar el nodo de otra persona expondrá cierta información a ellos, como la dirección IP desde la que te conectas a él, las marcas de tiempo en que sincronizas tu cartera, y las transacciones que envías desde tu cartera (aunque ningún otro detalle sobre esas transacciones). Alternativamente, puedes conectarte al nodo de Monero de otra persona a través de [Tor](cap-35.md#tor), [I2P](cap-35.md#i2p-the-invisible-internet-project), o una [VPN](cap-17-anexo.md).

### Comprar Monero

[Consejos generales para adquirir Monero](cap-43.md#adquisicion){ .md-button }

Hay numerosos exchanges centralizados (CEX) así como mercados P2P donde puedes comprar y vender Monero. Algunos de ellos requieren que te identifiques (KYC) para cumplir con las regulaciones contra el blanqueo de capitales. Sin embargo, debido a las características de privacidad de Monero, lo único que se sabe al vendedor es *que* compraste Monero, pero no cuánto posees ni dónde lo gastas (después de que sale del exchange). Algunos lugares reputados para comprar Monero incluyen:

- [Kraken](https://kraken.com): Un CEX bien conocido. El registro y KYC son obligatorios. Se aceptan pagos con tarjeta y transferencias bancarias. Asegúrate de no dejar tu Monero recién comprado en la plataforma de Kraken después de la compra; retíralos a una cartera de autocustodia. Monero no está disponible en todas las jurisdicciones en las que opera Kraken.[^1]
- [Cake Wallet](https://cakewallet.com): Una cartera multiplataforma de autocustodia para Monero y otras criptomonedas. Puedes comprar Monero directamente en la aplicación usando pagos con tarjeta o transferencias bancarias (a través de proveedores de terceros como [Guardarian](https://guardarian.com) o [DFX](https://dfx.swiss)).[^2] El KYC generalmente no es requerido, pero depende de tu país y de la cantidad que estés comprando. En países donde no es posible comprar Monero directamente, también puedes usar un proveedor dentro de Cake Wallet para primero comprar otra criptomoneda como Bitcoin, Bitcoin Cash o Litecoin y luego intercambiarla por Monero dentro de la aplicación.
    - [Monero.com](https://monero.com) es un sitio web asociado donde puedes comprar Monero y otras criptomonedas sin tener que descargar una aplicación. Los fondos simplemente se enviarán a la dirección de cartera de tu elección.

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- La criptomoneda debe proporcionar transacciones privadas/irastreadas por defecto.

<div class="admonition tip" markdown>
<p class="admonition-title">Avisos importantes</p>

El contenido aquí no es asesoramiento legal ni financiero. No respaldamos ni alentamos actividades ilícitas, y no respaldamos ni alentamos nada que viole los términos de servicio de una empresa. Consulta con un profesional para confirmar que estas recomendaciones son legales y están disponibles en tu jurisdicción. [Ver todos los avisos](cap-65-anexo-c.md).

</div>

[^1]: Puedes referirte a las siguientes páginas para información actualizada sobre los países en los que Kraken **no** permite la compra de Monero: [¿Dónde tiene licencia o está regulado Kraken?](https://support.kraken.com/hc/en-us/articles/where-is-kraken-licensed-or-regulated) y [Soporte para Monero (XMR) en Europa](https://support.kraken.com/hc/en-us/articles/support-for-monero-xmr-in-europe).
[^2]: Puedes referirte a las siguientes páginas para información actualizada sobre los países en los que Cake Wallet y Monero.com **solo** permiten la compra directa de Monero (a través de proveedores de terceros): [¿Qué países atiende DFX?](https://docs.dfx.swiss/en/faq.html#which-countries-are-served-by-dfx) y [¿Cuáles son los países/regiones compatibles? (Guardarian)](https://guardarian.freshdesk.com/support/solutions/articles/80001151826-what-are-the-supported-countries-regions).
