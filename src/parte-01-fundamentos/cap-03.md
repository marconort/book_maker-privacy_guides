---
fuente: "upstream/privacyguides.org/docs/basics/common-threats.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Amenazas comunes"
icon: 'material/eye-outline'
descripcion: Tu modelo de amenazas es personal, pero estas son algunas de las cosas que le importan a muchos visitantes de este sitio.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

En términos generales, categorizamos nuestras recomendaciones según las [amenazas](cap-02.md) u objetivos que aplican a la mayoría de la gente. ==Puede que te preocupen ninguna, una, algunas o todas estas posibilidades==, y las herramientas y servicios que utilices dependerán de cuáles sean tus objetivos. Puede que tengas amenazas específicas fuera de estas categorías, lo cual está perfectamente bien. Lo importante es desarrollar una comprensión de los beneficios y carencias de las herramientas que elijas usar, porque prácticamente ninguna de ellas te protegerá de todas las amenazas.

<span class="pg-purple">:material-incognito: **Anonimato**</span>

:   Proteger tu actividad en línea de tu identidad real, protegiéndote de personas que intentan descubrir *tu* identidad específicamente.

<span class="pg-red">:material-target-account: **Ataques dirigidos**</span>

:   Estar protegido de piratas informáticos u otros actores maliciosos que intentan obtener acceso a *tus* datos o dispositivos específicamente.

<span class="pg-viridian">:material-package-variant-closed-remove: **Ataques a la cadena de suministro**</span>

:    Normalmente, una forma de <span class="pg-red">:material-target-account: Ataque dirigido</span> que se centra en una vulnerabilidad o explotación introducida en un software por lo demás bueno, ya sea directamente o a través de una dependencia de un tercero.

<span class="pg-orange">:material-bug-outline: **Ataques pasivos**</span>

:   Estar protegido de cosas como el malware, las filtraciones de datos y otros ataques que se realizan contra muchas personas a la vez.

<span class="pg-teal">:material-server-network: **Proveedores de servicios**</span>

:   Proteger tus datos de los proveedores de servicios (por ejemplo, con cifrado de extremo a extremo, que hace que tus datos sean ilegibles para el servidor).

<span class="pg-blue">:material-eye-outline: **Vigilancia masiva**</span>

:  Protección frente a agencias gubernamentales, organizaciones, sitios web y servicios que colaboran para rastrear tus actividades.

<span class="pg-brown">:material-account-cash: **Capitalismo de vigilancia**</span>

:   Protegerte de las grandes redes publicitarias, como las de Google y Facebook, así como de una infinidad de otros recolectores de datos de terceros.

<span class="pg-green">:material-account-search: **Exposición pública**</span>

:   Limitar la información sobre ti que es accesible en línea —para los motores de búsqueda o el público en general—.

<span class="pg-blue-gray">:material-close-outline: **Censura**</span>

:   Evitar el acceso censurado a la información o ser censurado tú mismo al expresarte en línea.

Algunas de estas amenazas pueden ser más importantes para ti que otras, dependiendo de tus preocupaciones específicas. Por ejemplo, un desarrollador de software con acceso a datos valiosos o críticos puede estar principalmente preocupado por los <span class="pg-viridian">:material-package-variant-closed-remove: Ataques a la cadena de suministro</span> y los <span class="pg-red">:material-target-account: Ataques dirigidos</span>. Probablemente seguirá queriendo proteger sus datos personales para que no sean recogidos en programas de <span class="pg-blue">:material-eye-outline: Vigilancia masiva</span>. Del mismo modo, mucha gente puede estar principalmente preocupada por la <span class="pg-green">:material-account-search: Exposición pública</span> de sus datos personales, pero aun así debería desconfiar de los problemas centrados en la seguridad, como los <span class="pg-orange">:material-bug-outline: Ataques pasivos</span> —por ejemplo, el malware que afecta a sus dispositivos—.

## Anonimato frente a privacidad

<span class="pg-purple">:material-incognito: Anonimato</span>

El anonimato a menudo se confunde con la privacidad, pero son conceptos distintos. Mientras que la privacidad es un conjunto de decisiones que tomas sobre cómo se utilizan y comparten tus datos, el anonimato es la disociación completa de tus actividades en línea de tu identidad real.

Los denunciantes y periodistas, por ejemplo, pueden tener un modelo de amenazas mucho más extremo que requiere anonimato total. Eso no es solo ocultar lo que hacen, qué datos tienen y no ser pirateados por actores maliciosos o gobiernos, sino también ocultar quiénes son por completo. A menudo sacrificarán cualquier tipo de comodidad si eso significa proteger su anonimato, privacidad o seguridad, porque sus vidas podrían depender de ello. La mayoría de la gente no necesita llegar tan lejos.

## Seguridad y privacidad

<span class="pg-orange">:material-bug-outline: Ataques pasivos</span>

La seguridad y la privacidad también se confunden a menudo, porque necesitas seguridad para obtener cualquier atisbo de privacidad: utilizar herramientas —incluso si son privadas por diseño— es inútil si los atacantes pudieran explotarlas fácilmente y luego publicaran tus datos. Sin embargo, lo contrario no es necesariamente cierto: el servicio más seguro del mundo *no es necesariamente* privado. El mejor ejemplo de esto es confiar tus datos a Google, que, dada su escala, ha tenido pocos incidentes de seguridad al emplear a expertos en seguridad líderes en la industria para proteger su infraestructura. Aunque Google ofrece servicios muy seguros, muy poca gente consideraría que sus datos son privados en los productos gratuitos de consumo de Google (Gmail, YouTube, etc.).

Cuando se trata de la seguridad de las aplicaciones, generalmente no sabemos (y a veces no podemos saber) si el software que utilizamos es malicioso o podría volverse malicioso algún día. Incluso con los desarrolladores más confiables, generalmente no hay garantía de que su software no tenga una vulnerabilidad grave que más tarde pueda ser explotada.

Para minimizar el daño que *podría* hacer un programa malicioso, deberías emplear seguridad mediante compartimentación. Por ejemplo, esto podría venir en forma de usar diferentes ordenadores para diferentes trabajos, usar máquinas virtuales para separar diferentes grupos de aplicaciones relacionadas, o usar un sistema operativo seguro con un fuerte enfoque en el aislamiento de aplicaciones y el control de acceso obligatorio.

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Los sistemas operativos móviles generalmente tienen un mejor aislamiento de aplicaciones que los sistemas operativos de escritorio: las aplicaciones no pueden obtener acceso root y requieren permiso para acceder a los recursos del sistema.

Los sistemas operativos de escritorio generalmente van por detrás en cuanto a un aislamiento adecuado. ChromeOS tiene capacidades de aislamiento similares a Android, y macOS tiene control total de permisos del sistema (y los desarrolladores pueden optar por el aislamiento para las aplicaciones). Sin embargo, estos sistemas operativos sí transmiten información identificativa a sus respectivos fabricantes. Linux tiende a no enviar información a los proveedores del sistema, pero tiene una protección deficiente contra exploits y aplicaciones maliciosas. Esto se puede mitigar en cierta medida con distribuciones especializadas que hacen un uso significativo de máquinas virtuales o contenedores, como [Qubes OS](../desktop.md#qubes-os).

</div>

## Ataques contra individuos específicos

<span class="pg-red">:material-target-account: Ataques dirigidos</span>

Los ataques dirigidos contra una persona específica son más problemáticos de abordar. Los ataques comunes incluyen el envío de documentos maliciosos por correo electrónico, la explotación de vulnerabilidades (por ejemplo, en navegadores y sistemas operativos) y los ataques físicos. Si esto te preocupa, deberías emplear estrategias de mitigación de amenazas más avanzadas.

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Por diseño, los **navegadores web**, los **clientes de correo electrónico** y las **aplicaciones ofimáticas** normalmente ejecutan código no confiable, enviado a ti por terceros. Ejecutar múltiples máquinas virtuales —para separar aplicaciones como estas de tu sistema anfitrión, así como entre sí— es una técnica que puedes usar para mitigar la probabilidad de que un exploit en estas aplicaciones comprometa el resto de tu sistema. Por ejemplo, tecnologías como Qubes OS o Microsoft Defender Application Guard en Windows proporcionan métodos convenientes para hacer esto.

</div>

Si te preocupan los **ataques físicos**, deberías usar un sistema operativo con una implementación de arranque verificado seguro, como Android, iOS, macOS o [Windows (con TPM)](https://learn.microsoft.com/windows/security/information-protection/secure-the-windows-10-boot-process). También deberías asegurarte de que tu unidad está cifrada y de que el sistema operativo utiliza un TPM o un Secure [Enclave](https://support.apple.com/guide/security/secure-enclave-sec59b0b31ff/1/web/1) o [Element](https://developers.google.com/android/security/android-ready-se) para limitar los intentos de introducir la contraseña de cifrado. Deberías evitar compartir tu ordenador con personas en las que no confías, porque la mayoría de los sistemas operativos de escritorio no cifran los datos por separado para cada usuario.

## Ataques contra ciertas organizaciones

<span class="pg-viridian">:material-package-variant-closed-remove: Ataques a la cadena de suministro</span>

Los ataques a la cadena de suministro son frecuentemente una forma de <span class="pg-red">:material-target-account: Ataque dirigido</span> hacia empresas, gobiernos y activistas, aunque también pueden acabar comprometiendo al público en general.

<div class="admonition example" markdown>
<p class="admonition-title">Ejemplo</p>

Un ejemplo notable de esto ocurrió en 2017 cuando M.E.Doc, un popular software de contabilidad en Ucrania, fue infectado con el virus *NotPetya*, infectando posteriormente con ransomware a las personas que descargaron ese software. NotPetya en sí era un ataque de ransomware que impactó a más de 2000 empresas en varios países, y se basaba en el exploit *EternalBlue* desarrollado por la NSA para atacar ordenadores Windows a través de la red.

</div>

Hay pocas formas en las que este tipo de ataque podría llevarse a cabo:

1. Un colaborador o empleado podría primero abrirse camino hasta una posición de poder dentro de un proyecto u organización, y luego abusar de esa posición añadiendo código malicioso.
2. Un desarrollador puede ser coaccionado por una parte externa para añadir código malicioso.
3. Un individuo o grupo podría identificar una dependencia de software de terceros (también conocida como librería) y trabajar para infiltrarla con los dos métodos anteriores, sabiendo que será utilizada por desarrolladores de software «aguas abajo».

Estos tipos de ataques pueden requerir mucho tiempo y preparación para realizarlos y son arriesgados porque pueden ser detectados, particularmente en proyectos de código abierto si son populares y tienen interés externo. Desafortunadamente, también son uno de los más peligrosos, ya que son muy difíciles de mitigar por completo. Animaríamos a los lectores a usar únicamente software que tenga buena reputación y haga un esfuerzo por reducir el riesgo:

1. Adoptar únicamente software popular que lleve un tiempo disponible. Cuanto más interés haya en un proyecto, mayor será la probabilidad de que partes externas noten cambios maliciosos. Un actor malicioso también necesitará gastar más tiempo ganando la confianza de la comunidad con contribuciones significativas.
2. Buscar software que publique binarios con plataformas de infraestructura de compilación ampliamente utilizadas y confiables, en lugar de estaciones de trabajo de desarrolladores o servidores autoalojados. Algunos sistemas como GitHub Actions te permiten inspeccionar el script de compilación que se ejecuta públicamente para mayor confianza. Esto disminuye la probabilidad de que el malware en la máquina de un desarrollador pueda infectar sus paquetes, y da confianza de que los binarios producidos se producen de hecho correctamente.
3. Buscar la firma de código en commits individuales del código fuente y en las publicaciones, lo que crea un rastro auditable de quién hizo qué. Por ejemplo: ¿Estaba el código malicioso en el repositorio de software? ¿Qué desarrollador lo añadió? ¿Se añadió durante el proceso de compilación?
4. Comprobar si el código fuente tiene mensajes de commit significativos (como [commits convencionales](https://conventionalcommits.org)) que expliquen qué se supone que debe lograr cada cambio. Los mensajes claros pueden facilitar que personas externas al proyecto verifiquen, auditen y encuentren errores.
5. Tener en cuenta el número de colaboradores o mantenedores que tiene un programa. Un desarrollador solitario puede ser más susceptible de ser coaccionado para añadir código malicioso por una parte externa, o de habilitar negligentemente un comportamiento indeseable. Esto puede significar que el software desarrollado por «Big Tech» tiene más escrutinio que un desarrollador solitario que no responde ante nadie.

## Privacidad frente a los proveedores de servicios

<span class="pg-teal">:material-server-network: Proveedores de servicios</span>

Vivimos en un mundo donde casi todo está conectado a internet. Nuestros mensajes, correos electrónicos e interacciones sociales «privados» se almacenan típicamente en un servidor, en algún lugar. Generalmente, cuando envías un mensaje a alguien, se almacena en un servidor, y cuando tu amigo quiere leer el mensaje, el servidor se lo mostrará.

El problema obvio con esto es que el proveedor de servicios (o un pirata informático que haya comprometido el servidor) puede acceder a tus conversaciones cuando y como quiera, sin que tú lo sepas nunca. Esto se aplica a muchos servicios comunes, como los mensajes SMS, Telegram y Discord.

Afortunadamente, el cifrado de extremo a extremo puede aliviar este problema cifrando las comunicaciones entre tú y tus destinatarios deseados antes de que se envíen siquiera al servidor. La confidencialidad de tus mensajes está garantizada, asumiendo que el proveedor de servicios no tiene acceso a las claves privadas de ninguna de las partes.

<div class="admonition note" markdown>
<p class="admonition-title">Nota sobre el cifrado basado en web</p>

En la práctica, la efectividad de las diferentes implementaciones de cifrado de extremo a extremo varía. Las aplicaciones, como [Signal](../real-time-communication.md#signal), se ejecutan de forma nativa en tu dispositivo, y cada copia de la aplicación es la misma en las diferentes instalaciones. Si el proveedor de servicios introdujera una [puerta trasera](https://es.wikipedia.org/wiki/Puerta_trasera_(inform%C3%A1tica)) en su aplicación —en un intento de robar tus claves privadas— podría detectarse más tarde mediante [ingeniería inversa](https://es.wikipedia.org/wiki/Ingenier%C3%ADa_inversa).

Por otro lado, las implementaciones de cifrado de extremo a extremo basadas en web, como la aplicación web de Proton Mail o el *Web Vault* de Bitwarden, dependen de que el servidor sirva dinámicamente código JavaScript al navegador para gestionar la criptografía. Un servidor malicioso puede dirigirse a ti y enviarte código JavaScript malicioso para robar tu clave de cifrado (y sería extremadamente difícil de notar). Debido a que el servidor puede optar por servir diferentes clientes web a diferentes personas —incluso si notaras el ataque— sería increíblemente difícil demostrar la culpabilidad del proveedor.

Por tanto, deberías usar aplicaciones nativas en lugar de clientes web siempre que sea posible.

</div>

Incluso con cifrado de extremo a extremo, los proveedores de servicios pueden seguir elaborando un perfil sobre ti basándose en los **metadatos**, que normalmente no están protegidos. Aunque el proveedor de servicios no puede leer tus mensajes, puede seguir observando cosas importantes, como con quién hablas, con qué frecuencia les escribes y cuándo sueles estar activo. La protección de los metadatos es bastante poco común y —si está dentro de tu [modelo de amenazas](cap-02.md)— deberías prestar mucha atención a la documentación técnica del software que estás utilizando para ver si hay alguna minimización o protección de metadatos.

## Programas de vigilancia masiva

<span class="pg-blue">:material-eye-outline: Vigilancia masiva</span>

La vigilancia masiva es el intrincado esfuerzo por monitorizar el «comportamiento, muchas actividades o información» de toda una población (o una fracción sustancial de ella).[^1] A menudo se refiere a programas gubernamentales, como los [divulgados por Edward Snowden en 2013](https://es.wikipedia.org/wiki/Revelaciones_sobre_la_vigilancia_global_(2013-presente)). Sin embargo, también puede ser llevada a cabo por corporaciones, ya sea en nombre de agencias gubernamentales o por iniciativa propia.

<div class="admonition abstract" markdown>
<p class="admonition-title">Atlas of Surveillance</p>

Si quieres saber más sobre los métodos de vigilancia y cómo se implementan en tu ciudad, también puedes echar un vistazo al [Atlas of Surveillance](https://atlasofsurveillance.org) de la [Electronic Frontier Foundation](https://eff.org).

En Francia, puedes consultar el sitio web [Technopolice](https://technopolice.fr/villes) mantenido por la asociación sin ánimo de lucro La Quadrature du Net.

</div>

Los gobiernos a menudo justifican los programas de vigilancia masiva como medios necesarios para combatir el terrorismo y prevenir delitos. Sin embargo, como violaciones de los derechos humanos, se utilizan con mayor frecuencia para dirigirse de manera desproporcionada a grupos minoritarios y disidentes políticos, entre otros.

<div class="admonition quote" markdown>
<p class="admonition-title">ACLU: <em><a href="https://aclu.org/news/national-security/the-privacy-lesson-of-9-11-mass-surveillance-is-not-the-way-forward">La lección de privacidad del 11-S: la vigilancia masiva no es el camino a seguir</a></em></p>

Ante las revelaciones de Edward Snowden sobre programas gubernamentales como [PRISM](https://es.wikipedia.org/wiki/PRISM) y [Upstream](https://es.wikipedia.org/wiki/Upstream_(NSA)), altos cargos de inteligencia también admitieron que la NSA llevaba años recopilando en secreto registros sobre prácticamente todas las llamadas telefónicas de estadounidenses —quién llama a quién, cuándo se realizan esas llamadas y cuánto duran—. Este tipo de información, cuando es acumulada por la NSA día tras día, puede revelar detalles increíblemente sensibles sobre las vidas y asociaciones de las personas, como si han llamado a un pastor, a un proveedor de abortos, a un consejero de adicciones o a una línea de prevención del suicidio.

</div>

A pesar de la creciente vigilancia masiva en Estados Unidos, el gobierno ha descubierto que programas de vigilancia masiva como la Sección 215 han tenido «poco valor único» con respecto a la hora de detener delitos reales o complots terroristas, con esfuerzos que en gran medida duplican los propios programas de vigilancia selectiva del FBI.[^2]

En línea, pueden rastrearte mediante una variedad de métodos, que incluyen, entre otros:

- Tu dirección IP
- Las cookies del navegador
- Los datos que envías a los sitios web
- La huella digital de tu navegador o dispositivo
- La correlación del método de pago

Si te preocupan los programas de vigilancia masiva, puedes usar estrategias como compartimentar tus identidades en línea, mezclarte con otros usuarios o, siempre que sea posible, simplemente evitar dar información identificativa.

## La vigilancia como modelo de negocio

<span class="pg-brown">:material-account-cash: Capitalismo de vigilancia</span>

> El capitalismo de vigilancia es un sistema económico centrado en la captura y mercantilización de datos personales con el propósito principal de obtener beneficios.[^3]

Para mucha gente, el rastreo y la vigilancia por parte de corporaciones privadas es una preocupación creciente. Las redes publicitarias omnipresentes, como las operadas por Google y Facebook, abarcan internet mucho más allá de los sitios que controlan, rastreando tus acciones a lo largo del camino. Utilizar herramientas como los bloqueadores de contenido para limitar las solicitudes de red a sus servidores, y leer las políticas de privacidad de los servicios que utilizas puede ayudarte a evitar muchos adversarios básicos (aunque no puede prevenir completamente el rastreo).[^4]

Además, incluso las empresas fuera de la industria *AdTech* o del rastreo pueden compartir tu información con [corredores de datos](https://es.wikipedia.org/wiki/Corredor_de_datos) (como Cambridge Analytica, Experian o Datalogix) u otras partes. No puedes suponer automáticamente que tus datos están seguros solo porque el servicio que estás utilizando no se enmarca en el modelo de negocio típico de AdTech o rastreo. La protección más fuerte contra la recolección corporativa de datos es cifrar u ofuscar tus datos siempre que sea posible, dificultando que diferentes proveedores correlacionen datos entre sí y construyan un perfil sobre ti.

## Limitar la información pública

<span class="pg-green">:material-account-search: Exposición pública</span>

La mejor manera de mantener tus datos privados es simplemente no hacerlos públicos en primer lugar. Eliminar la información no deseada que encuentres sobre ti en línea es uno de los mejores primeros pasos que puedes dar para recuperar tu privacidad.

- [Consulta nuestra guía sobre eliminación de cuentas :material-arrow-right-drop-circle:](cap-06.md)

En los sitios donde sí compartes información, comprobar la configuración de privacidad de tu cuenta para limitar lo ampliamente que se difunden esos datos es muy importante. Por ejemplo, activa el «modo privado» en tus cuentas si se te da la opción: esto asegura que tu cuenta no sea indexada por los motores de búsqueda y que no pueda verse sin tu permiso.

Si ya has enviado tu información real a sitios que no deberían tenerla, considera usar tácticas de desinformación, como enviar información ficticia relacionada con esa identidad en línea. Esto hace que tu información real sea indistinguible de la información falsa.

## Evitar la censura

<span class="pg-blue-gray">:material-close-outline: Censura</span>

La censura en línea puede ser llevada a cabo (en diversos grados) por actores que incluyen gobiernos totalitarios, administradores de red y proveedores de servicios. Estos esfuerzos por controlar la comunicación y restringir el acceso a la información siempre serán incompatibles con el derecho humano a la Libertad de Expresión.[^5]

La censura en plataformas corporativas es cada vez más común, ya que plataformas como Twitter y Facebook ceden ante la demanda pública, las presiones del mercado y las presiones de agencias gubernamentales. Las presiones gubernamentales pueden ser solicitudes encubiertas a empresas, como la [petición de la Casa Blanca](https://nytimes.com/2012/09/17/technology/on-the-web-a-fine-line-on-free-speech-across-globe.html) de retirar un vídeo provocador de YouTube, o abiertos, como el gobierno chino exigiendo a las empresas que se adhieran a un estricto régimen de censura.

Las personas preocupadas por la amenaza de la censura pueden usar tecnologías como [Tor](../advanced/tor-overview.md) para eludirla, y apoyar plataformas de comunicación resistentes a la censura como [Matrix](../social-networks.md#element), que no tiene una autoridad de cuentas centralizada que pueda cerrar cuentas arbitrariamente.

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

Aunque eludir la censura en sí puede ser fácil, ocultar el hecho de que lo estás haciendo puede ser muy problemático.

Deberías considerar qué aspectos de la red puede observar tu adversario, y si tienes una negación plausible de tus acciones. Por ejemplo, usar [DNS cifrado](../advanced/dns-overview.md#what-is-encrypted-dns) puede ayudarte a eludir sistemas de censura rudimentarios basados en DNS, pero no puede ocultar realmente lo que estás visitando a tu ISP. Una VPN o Tor pueden ayudar a ocultar lo que estás visitando a los administradores de red, pero no pueden ocultar que estás usando esas redes en primer lugar. Los transportes conectables (como Obfs4proxy, Meek o Shadowsocks) pueden ayudarte a eludir cortafuegos que bloquean protocolos comunes de VPN o Tor, pero tus intentos de elusión aún pueden ser detectados por métodos como el sondeo o la [inspección profunda de paquetes](https://es.wikipedia.org/wiki/Inspecci%C3%B3n_profunda_de_paquetes).

</div>

Siempre debes considerar los riesgos de intentar eludir la censura, las consecuencias potenciales y cuán sofisticado puede ser tu adversario. Deberías ser cauteloso con tu selección de software y tener un plan de respaldo en caso de que te descubran.

[^1]: Wikipedia: [*Mass Surveillance*](https://en.wikipedia.org/wiki/Mass_surveillance) y [*Surveillance*](https://en.wikipedia.org/wiki/Surveillance).
[^2]: United States Privacy and Civil Liberties Oversight Board: [*Report on the Telephone Records Program Conducted under Section 215*](https://documents.pclob.gov/prod/Documents/OversightReport/ec542143-1079-424a-84b3-acc354698560/215-Report_on_the_Telephone_Records_Program.pdf)
[^3]: Wikipedia: [*Capitalismo de vigilancia*](https://es.wikipedia.org/wiki/Capitalismo_de_vigilancia)
[^4]: «[Enumerar la maldad](https://ranum.com/security/computer_security/editorials/dumb)» (o «listar todas las cosas malas que sabemos»), como hacen muchos bloqueadores de contenido y programas antivirus, no logra protegerte adecuadamente de amenazas nuevas y desconocidas porque aún no se han añadido a la lista de filtros. También deberías emplear otras técnicas de mitigación.
[^5]: Naciones Unidas: [*Declaración Universal de Derechos Humanos*](https://www.un.org/es/about-us/universal-declaration-of-human-rights).
