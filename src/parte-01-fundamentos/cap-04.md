---
fuente: "upstream/privacyguides.org/docs/basics/common-misconceptions.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Conceptos erróneos comunes"
icon: 'material/robot-confused'
descripcion: La privacidad no es un tema sencillo, y es fácil dejarse llevar por afirmaciones de marketing y otra desinformación.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

## «El software de código abierto siempre es seguro» o «El software propietario es más seguro»

Estos mitos provienen de una serie de prejuicios, pero el hecho de que el código fuente esté disponible y cómo se licencia el software no afecta inherentemente a su seguridad de ninguna manera. ==El software de código abierto tiene el *potencial* de ser más seguro que el software propietario, pero no hay absolutamente ninguna garantía de que sea así.== Cuando evalúes software, deberías fijarte en la reputación y la seguridad de cada herramienta de forma individual.

El software de código abierto *puede* ser auditado por terceros, y a menudo es más transparente sobre posibles vulnerabilidades que sus equivalentes propietarios. También te permite revisar el código y desactivar cualquier funcionalidad sospechosa que encuentres. Sin embargo, *a menos que lo hagas*, no hay garantía de que el código haya sido evaluado alguna vez, especialmente en proyectos de software más pequeños. El proceso de desarrollo abierto también ha sido a veces explotado para introducir nuevas vulnerabilidades conocidas como [:material-package-variant-closed-remove: Ataques a la cadena de suministro](cap-03.md#ataques-contra-ciertas-organizaciones){ .pg-viridian }, que se discuten más a fondo en nuestra página de [Amenazas comunes](cap-03.md).[^1]

Por otro lado, el software propietario es menos transparente, pero eso no implica que no sea seguro. Los grandes proyectos de software propietario pueden ser auditados internamente y por agencias de terceros, y los investigadores de seguridad independientes todavía pueden encontrar vulnerabilidades con técnicas como la ingeniería inversa.

Para evitar decisiones sesgadas, es *vital* que evalúes los estándares de privacidad y seguridad del software que utilizas.

## «Cambiar la confianza puede aumentar la privacidad»

Hablamos mucho de «cambiar la confianza» cuando discutimos soluciones como las VPN (que desplazan la confianza que depositas en tu ISP al proveedor de la VPN). Aunque esto protege tus datos de navegación de tu ISP *específicamente*, el proveedor de VPN que elijas sigue teniendo acceso a tus datos de navegación: tus datos no están completamente seguros frente a todas las partes. Esto significa que:

1. Debes tener precaución al elegir un proveedor al que trasladar la confianza.
2. Aun así deberías usar otras técnicas, como el cifrado de extremo a extremo, para proteger tus datos por completo. Simplemente desconfiar de un proveedor para confiar en otro no asegura tus datos.

## «Las soluciones centradas en la privacidad son inherentemente confiables»

Centrarse únicamente en las políticas de privacidad y el marketing de una herramienta o proveedor puede cegarte ante sus debilidades. Cuando busques una solución más privada, deberías determinar cuál es el problema subyacente y encontrar soluciones técnicas a ese problema. Por ejemplo, puede que quieras evitar Google Drive, que da a Google acceso a todos tus datos. El problema subyacente en este caso es la falta de cifrado de extremo a extremo, así que deberías asegurarte de que el proveedor al que cambies realmente implemente cifrado de extremo a extremo, o usar una herramienta (como [Cryptomator](../encryption.md#cryptomator-nube)) que proporcione cifrado de extremo a extremo en cualquier proveedor de nube. Cambiar a un proveedor «centrado en la privacidad» (que no implemente cifrado de extremo a extremo) no resuelve tu problema: simplemente desplaza la confianza de Google a ese proveedor.

Las políticas de privacidad y las prácticas empresariales de los proveedores que elijas son muy importantes, pero deben considerarse secundarias a las garantías técnicas de tu privacidad: no deberías trasladar la confianza a otro proveedor cuando confiar en un proveedor no es un requisito en absoluto.

## «Complicado es mejor»

A menudo vemos a gente describiendo modelos de amenazas de privacidad que son excesivamente complejos. A menudo, estas soluciones incluyen problemas como múltiples cuentas de correo electrónico o configuraciones complicadas con muchas piezas móviles y condiciones. Las respuestas suelen ser respuestas a «¿Cuál es la mejor manera de hacer *X*?»

Encontrar la «mejor» solución para ti no significa necesariamente que busques una solución infalible con docenas de condiciones —estas soluciones a menudo son difíciles de usar de forma realista—. Como discutimos anteriormente, la seguridad a menudo conlleva un coste en comodidad. A continuación, ofrecemos algunos consejos:

1. ==Las acciones deben servir a un propósito concreto:== piensa en cómo hacer lo que quieres con la menor cantidad de acciones.
2. ==Elimina los puntos de fallo humano:== fallamos, nos cansamos y olvidamos cosas. Para mantener la seguridad, evita depender de condiciones y procesos manuales que tengas que recordar.
3. ==Usa el nivel de protección adecuado para lo que pretendes.== A menudo vemos recomendaciones de soluciones supuestamente a prueba de fuerzas del orden o citaciones judiciales. Estas a menudo requieren conocimientos especializados y generalmente no son lo que la gente quiere. No tiene sentido construir un modelo de amenazas intrincado para el anonimato si puedes ser desanonimizado fácilmente por un simple descuido.

Entonces, ¿cómo podría ser esto?

Uno de los modelos de amenazas más claros es aquel en el que la gente *sabe quién eres* y otro en el que no lo saben. Siempre habrá situaciones en las que debas declarar tu nombre legal y otras en las que no sea necesario.

1. **Identidad conocida** - Una identidad conocida se usa para cosas en las que debes declarar tu nombre. Hay muchos documentos legales y contratos en los que se requiere una identidad legal. Esto puede ir desde abrir una cuenta bancaria, firmar un contrato de alquiler, obtener un pasaporte, declaraciones aduaneras al importar artículos, o tratar con tu gobierno de cualquier otra forma. Estas cosas suelen dar lugar a credenciales como tarjetas de crédito, comprobaciones de crédito, números de cuenta y posiblemente direcciones físicas.

   No sugerimos usar una VPN o Tor para ninguna de estas cosas, ya que tu identidad ya es conocida por otros medios.

    <div class="admonition tip" markdown>
    <p class="admonition-title">Consejo</p>

    Al comprar por internet, el uso de una [taquilla de paquetería](https://es.wikipedia.org/wiki/Taquilla_de_paqueter%C3%ADa) puede ayudar a mantener privada tu dirección física.

    </div>

2. **Identidad desconocida** - Una identidad desconocida podría ser un seudónimo estable que uses regularmente. No es anónima porque no cambia. Si formas parte de una comunidad en línea, puede que desees conservar una persona que otros conocen. Este seudónimo no es anónimo porque —si se vigila durante el tiempo suficiente— los detalles sobre el propietario pueden revelar más información, como su forma de escribir, sus conocimientos generales sobre temas de interés, etc.

   Puede que desees usar una VPN para esto, para enmascarar tu dirección IP. Las transacciones financieras son más difíciles de enmascarar: podrías considerar el uso de criptomonedas anónimas, como [Monero](../cryptocurrency.md#monero). Emplear el cambio de altcoins también puede ayudar a disfrazar de dónde proviene tu moneda. Normalmente, los exchanges exigen que se complete KYC (conoce a tu cliente) antes de permitirte intercambiar moneda fiduciaria por cualquier tipo de criptomoneda. Las opciones de encuentro local también pueden ser una solución; sin embargo, a menudo son más caras y a veces también requieren KYC.

3. **Identidad anónima** - Incluso con experiencia, las identidades anónimas son difíciles de mantener durante largos periodos de tiempo. Deben ser identidades a corto plazo y de corta duración que se rotenen regularmente.

   Usar Tor puede ayudar con esto. También vale la pena señalar que es posible un mayor anonimato a través de la comunicación asíncrona: la comunicación en tiempo real es vulnerable al análisis de patrones de escritura (es decir, más de un párrafo de texto, distribuido en un foro, vía correo electrónico, etc.).

[^1]: Un ataque notable a la cadena de suministro ocurrió en marzo de 2024, cuando un mantenedor malicioso añadió una puerta trasera ofuscada en `xz`, una popular librería de compresión. La puerta trasera ([CVE-2024-3094](https://cve.org/CVERecord?id=CVE-2024-3094)) estaba destinada a dar a una parte desconocida acceso remoto a la mayoría de los servidores Linux vía SSH, pero fue descubierta antes de que se hubiera desplegado ampliamente.
