---
fuente: "upstream/privacyguides.org/docs/basics/account-creation.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Cómo crear cuentas en internet de forma privada"
titulo: "Creación de cuentas"
icon: 'material/account-plus'
descripcion: Crear cuentas en internet es prácticamente una necesidad, toma estos pasos para asegurarte de mantener la privacidad.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

A menudo la gente se registra en servicios sin pensarlo. Quizás sea un servicio de streaming para ver esa nueva serie de la que todo el mundo habla, o una cuenta que te da un descuento en tu cadena de comida rápida favorita. Sea cual sea el caso, deberías considerar las implicaciones para tus datos ahora y más adelante.

Existen riesgos asociados con cada nuevo servicio que utilizas. Filtraciones de datos; divulgación de información de clientes a terceros; empleados deshonestos accediendo a datos; todas son posibilidades que deben tenerse en cuenta cuando facilitas tu información. Necesitas tener la confianza de que puedes confiar en el servicio, y por eso no recomendamos almacenar datos valiosos en nada que no sean los productos más maduros y probados en batalla. Eso suele significar servicios que proporcionan cifrado de extremo a extremo y han sido sometidos a una auditoría criptográfica. Una auditoría aumenta la garantía de que el producto fue diseñado sin fallos de seguridad evidentes causados por un desarrollador inexperto.

También puede resultar difícil eliminar las cuentas en algunos servicios. A veces puede ser posible [sobrescribir los datos](cap-06.md#sobrescribir-la-informacion-de-la-cuenta) asociados a una cuenta, pero en otros casos el servicio mantendrá un historial completo de los cambios realizados en la cuenta.

## Condiciones del servicio y política de privacidad

Las Condiciones del Servicio (CdS) son las normas que aceptas seguir al usar el servicio. En los servicios más grandes, estas normas a menudo se aplican mediante sistemas automatizados. A veces estos sistemas automatizados pueden cometer errores. Por ejemplo, puedes ser baneado o bloqueado de tu cuenta en algunos servicios por usar una VPN o un número VoIP. Apelar tales baneos suele ser difícil, e implica un proceso automatizado también, que no siempre tiene éxito. Esta sería una de las razones por las que no sugeriríamos usar Gmail para el correo electrónico como ejemplo. El correo electrónico es crucial para el acceso a otros servicios en los que podrías haberte registrado.

La Política de Privacidad es la forma en que el servicio dice que utilizará tus datos, y vale la pena leerla para que entiendas cómo se utilizarán tus datos. Una empresa u organización podría no estar legalmente obligada a cumplir todo lo contenido en la política (depende de la jurisdicción). Recomendamos tener alguna idea de cuáles son tus leyes locales y qué permiten a un proveedor recopilar.

Recomendamos buscar términos particulares como «recopilación de datos», «análisis de datos», «cookies», «anuncios» o servicios de «terceros». A veces podrás darte de baja de la recopilación de datos o de compartir tus datos, pero es mejor elegir un servicio que respete tu privacidad desde el principio.

Ten en cuenta que también estás depositando tu confianza en la empresa u organización y en que cumplirán con su propia política de privacidad.

## Métodos de autenticación

Normalmente hay varias formas de registrarse en una cuenta, cada una con sus propias ventajas e inconvenientes.

### Correo electrónico y contraseña

La forma más común de crear una nueva cuenta es mediante una dirección de correo electrónico y una contraseña. Al usar este método, deberías usar un gestor de contraseñas y seguir las [mejores prácticas](../passwords-overview.md) en materia de contraseñas.

<div class="admonition tip" markdown>
<p class="admonition-title">Consejo</p>

¡También puedes usar tu gestor de contraseñas para organizar otros métodos de autenticación! Simplemente añade la nueva entrada y rellena los campos apropiados; puedes añadir notas para cosas como preguntas de seguridad o una clave de respaldo.

</div>

Serás responsable de gestionar tus credenciales de inicio de sesión. Para mayor seguridad, puedes configurar [MFA](../multi-factor-authentication.md) en tus cuentas.

[Gestores de contraseñas recomendados](../passwords.md){ .md-button }

#### Alias de correo electrónico

Si no quieres dar tu dirección de correo electrónico real a un servicio, tienes la opción de usar un alias. Los describimos con más detalle en nuestra página de recomendación de servicios de correo electrónico. Esencialmente, los servicios de alias te permiten generar nuevas direcciones de correo electrónico que reenvían todos los correos a tu dirección principal. Esto puede ayudar a prevenir el rastreo entre servicios y ayudarte a gestionar los correos de marketing que a veces acompañan al proceso de registro. Estos pueden filtrarse automáticamente según el alias al que se envían.

Si un servicio sufre un pirateo, podrías empezar a recibir correos de phishing o spam en la dirección que usaste para registrarte. Usar alias únicos para cada servicio puede ayudar a identificar exactamente qué servicio fue pirateado.

[Servicios de alias de correo recomendados](../email-aliasing.md){ .md-button }

### «Iniciar sesión con...» (OAuth)

[Open Authorization (OAuth)](https://es.wikipedia.org/wiki/OAuth) es un protocolo de autenticación que te permite registrarte en un servicio sin compartir mucha información con el proveedor del servicio, si es que compartes alguna, utilizando una cuenta existente que tengas en otro servicio. Cada vez que veas algo como «Iniciar sesión con *nombre del proveedor*» en un formulario de registro, normalmente está usando OAuth.

Cuando inicias sesión con OAuth, se abrirá una página de inicio de sesión con el proveedor que elijas, y tu cuenta existente y tu nueva cuenta quedarán conectadas. Tu contraseña no se compartirá, pero normalmente sí se compartirá alguna información básica (puedes revisarla durante la solicitud de inicio de sesión). Este proceso es necesario cada vez que quieras iniciar sesión en la misma cuenta.

Las principales ventajas son:

- **Seguridad**: no tienes que confiar en las prácticas de seguridad del servicio en el que inicias sesión en lo que respecta al almacenamiento de tus credenciales de inicio de sesión, porque se almacenan con el proveedor externo de OAuth. Los proveedores de OAuth más comunes, como Apple y Google, suelen seguir las mejores prácticas de seguridad, auditan continuamente sus sistemas de autenticación y no almacenan las credenciales de forma inapropiada (como en texto plano).
- **Facilidad de uso**: varias cuentas se gestionan con un único inicio de sesión.

Pero hay desventajas:

- **Privacidad**: el proveedor de OAuth con el que inicias sesión sabrá los servicios que utilizas.
- **Centralización**: si la cuenta que utilizas para OAuth se ve comprometida, o no puedes iniciar sesión en ella, todas las demás cuentas conectadas a ella también se ven afectadas.

OAuth puede ser especialmente útil en aquellas situaciones en las que podrías beneficiarte de una integración más profunda entre servicios. Nuestra recomendación es limitar el uso de OAuth solo a donde lo necesites, y proteger siempre la cuenta principal con [MFA](../multi-factor-authentication.md).

Todos los servicios que usan OAuth serán tan seguros como la cuenta de tu proveedor de OAuth subyacente. Por ejemplo, si quieres asegurar una cuenta con una clave de hardware, pero ese servicio no admite claves de hardware, puedes asegurar la cuenta que utilizas con OAuth con una clave de hardware en su lugar, y ahora esencialmente tienes MFA con hardware en todas tus cuentas. Cabe señalar, sin embargo, que una autenticación débil en la cuenta de tu proveedor de OAuth significa que cualquier cuenta vinculada a ese inicio de sesión también será débil.

Existe un peligro adicional al usar *Iniciar sesión con Google*, *Facebook* u otro servicio, y es que típicamente el proceso de OAuth permite el intercambio de datos *bidireccional*. Por ejemplo, iniciar sesión en un foro con tu cuenta de Twitter podría conceder a ese foro acceso para hacer cosas en tu cuenta de Twitter, como publicar, leer tus mensajes o acceder a otros datos personales. Los proveedores de OAuth típicamente te presentarán una lista de cosas a las que estás concediendo acceso al servicio externo, y siempre deberías asegurarte de leer esa lista y no conceder inadvertidamente al servicio externo acceso a nada que no requiera.

Las aplicaciones maliciosas, particularmente en dispositivos móviles donde la aplicación tiene acceso a la sesión de WebView utilizada para iniciar sesión en el proveedor de OAuth, también pueden abusar de este proceso secuestrando tu sesión con el proveedor de OAuth y obteniendo acceso a tu cuenta de OAuth a través de esos medios. Usar la opción *Iniciar sesión con* con cualquier proveedor debería considerarse generalmente una cuestión de comodidad que solo usas con servicios en los que confías para no ser activamente maliciosos.

### Número de teléfono

Recomendamos evitar los servicios que requieren un número de teléfono para registrarse. Un número de teléfono puede identificarte a través de múltiples servicios y, dependiendo de los acuerdos de intercambio de datos, esto hará que tu uso sea más fácil de rastrear, particularmente si uno de esos servicios sufre una filtración, ya que el número de teléfono a menudo **no** está cifrado.

Deberías evitar dar tu número de teléfono real si puedes. Algunos servicios permitirán el uso de números VoIP, sin embargo estos a menudo activan sistemas de detección de fraude, haciendo que una cuenta sea bloqueada, por lo que no lo recomendamos para cuentas importantes.

En muchos casos necesitarás proporcionar un número desde el que puedas recibir SMS o llamadas, particularmente al comprar internacionalmente, en caso de que haya un problema con tu pedido en el control aduanero. Es común que los servicios utilicen tu número como método de verificación; ¡no te quedes bloqueado de una cuenta importante porque quisiste ser listo y dar un número falso!

### Nombre de usuario y contraseña

Algunos servicios te permiten registrarte sin usar una dirección de correo electrónico y solo te exigen que establezcas un nombre de usuario y una contraseña. Estos servicios pueden proporcionar un mayor anonimato cuando se combinan con una VPN o Tor. Ten en cuenta que para estas cuentas lo más probable es que **no haya forma de recuperar tu cuenta** en caso de que olvides tu nombre de usuario o contraseña.
