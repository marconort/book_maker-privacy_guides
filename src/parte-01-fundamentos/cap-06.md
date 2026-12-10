---
fuente: "upstream/privacyguides.org/docs/basics/account-deletion.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Eliminación de cuentas"
icon: material/account-remove
descripcion: Es fácil acumular un gran número de cuentas en internet. Aquí tienes algunos consejos sobre cómo podar tu colección.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Con el tiempo, puede ser fácil acumular una serie de cuentas en línea, muchas de las cuales puede que ya no utilices. Eliminar estas cuentas no utilizadas es un paso importante para reclamar tu privacidad, ya que las cuentas inactivas son vulnerables a filtraciones de datos. Una filtración de datos ocurre cuando la seguridad de un servicio se ve comprometida y la información protegida es vista, transmitida o robada por actores no autorizados. Las filtraciones de datos son, lamentablemente, algo [demasiado común](https://haveibeenpwned.com/PwnedWebsites) hoy en día, por lo que practicar una buena higiene digital es la mejor manera de minimizar el impacto que tienen en tu vida. El objetivo de esta guía es, entonces, ayudarte a navegar por el irritante proceso de eliminación de cuentas, a menudo dificultado por el [diseño engañoso](https://deceptive.design), para mejorar tu presencia en línea.

## Encontrar cuentas antiguas

### Gestor de contraseñas

Si tienes un gestor de contraseñas que has utilizado durante toda tu vida digital, esta parte será muy fácil. A menudo, incluyen funcionalidad incorporada para detectar si tus credenciales fueron expuestas en una filtración de datos —como el [Informe de Filtración de Datos](https://bitwarden.com/blog/have-you-been-pwned) de Bitwarden.

<figure markdown>
  ![Función de Informe de Filtración de Datos de Bitwarden](../assets/images-localized/account-deletion/exposed_passwords.png)
</figure>

Incluso si no has utilizado explícitamente un gestor de contraseñas antes, hay una posibilidad de que hayas usado el de tu navegador ([Firefox](https://support.mozilla.org/kb/password-manager-remember-delete-edit-logins), [Chrome](https://passwords.google.com/intro), [Edge](https://support.microsoft.com/microsoft-edge/save-or-forget-passwords-in-microsoft-edge-b4beecb0-f2a8-1ca0-f26f-9ec247a3f336)) o el de tu teléfono ([Google](https://passwords.google.com/intro) en Android de fábrica, [Contraseñas](https://support.apple.com/HT211146) en iOS) sin darte cuenta.

Las plataformas de escritorio también suelen tener un gestor de contraseñas que puede ayudarte a recuperar contraseñas que hayas olvidado:

- Windows: [Administrador de credenciales](https://support.microsoft.com/windows/accessing-credential-manager-1b5c916a-6a16-889f-8581-fc16e8165ac0)
- macOS: [Contraseñas](https://support.apple.com/HT211145)
- Linux: Gnome Keyring (accedido a través de [Seahorse](https://gitlab.gnome.org/GNOME/seahorse#seahorse)) o [KDE Wallet Manager](https://userbase.kde.org/KDE_Wallet_Manager)

### Correo electrónico

Si no usaste un gestor de contraseñas en el pasado, o crees que tienes cuentas que nunca se añadieron a tu gestor de contraseñas, otra opción es buscar en la(s) cuenta(s) de correo electrónico con la(s) que crees que te registraste. En tu cliente de correo, busca palabras clave como «verificar» o «bienvenido». Casi cada vez que creas una cuenta en línea, el servicio enviará un enlace de verificación o un mensaje introductorio a tu correo electrónico. Esta puede ser una buena manera de encontrar cuentas antiguas olvidadas.

## Eliminar cuentas antiguas

### Iniciar sesión

Para eliminar tus cuentas antiguas, primero tendrás que asegurarte de que puedes iniciar sesión en ellas. De nuevo, si la cuenta estaba en tu gestor de contraseñas, este paso es fácil. Si no, puedes intentar adivinar tu contraseña. Si eso falla, normalmente hay opciones para recuperar el acceso a tu cuenta, comúnmente disponibles a través de un enlace de «¿Olvidaste tu contraseña?» en la página de inicio de sesión. También puede ser posible que las cuentas que has abandonado ya hayan sido eliminadas —a veces los servicios podan todas las cuentas antiguas—.

Al intentar recuperar el acceso, si el sitio devuelve un mensaje de error diciendo que el correo electrónico no está asociado a una cuenta, o nunca recibes un enlace de restablecimiento después de varios intentos, entonces no tienes una cuenta con esa dirección de correo electrónico y deberías probar con otra diferente. Si no puedes averiguar qué dirección de correo electrónico usaste, o ya no tienes acceso a ese correo electrónico, puedes intentar contactar con el soporte al cliente del servicio. Desafortunadamente, no hay garantía de que puedas recuperar el acceso a tu cuenta.

### RGPD (solo residentes en el EEE)

Los residentes en el EEE tienen derechos adicionales en materia de supresión de datos especificados en el [Artículo 17](https://gdpr-info.eu/art-17-gdpr) del RGPD. Si te aplica, lee la política de privacidad de cualquier servicio dado para encontrar información sobre cómo ejercer tu derecho a la supresión. Leer la política de privacidad puede ser importante, ya que algunos servicios tienen una opción «Eliminar cuenta» que solo desactiva tu cuenta y para la eliminación real tienes que realizar una acción adicional. A veces la eliminación real puede implicar rellenar encuestas, enviar un correo electrónico al delegado de protección de datos del servicio o incluso demostrar tu residencia en el EEE. Si planeas seguir esta vía, **no** sobrescribas la información de la cuenta —tu identidad como residente en el EEE puede ser requerida—. Ten en cuenta que la ubicación del servicio no importa; el RGPD se aplica a cualquiera que sirva a usuarios europeos. Si el servicio no respeta tu derecho a la supresión, puedes contactar con tu [Autoridad de Protección de Datos](https://commission.europa.eu/law/law-topic/data-protection/reform/rights-citizens/redress/what-should-i-do-if-i-think-my-personal-data-protection-rights-havent-been-respected_es) nacional y podrías tener derecho a una compensación económica.

### Sobrescribir la información de la cuenta

En algunas situaciones en las que planeas abandonar una cuenta, puede tener sentido sobrescribir la información de la cuenta con datos falsos. Una vez que te hayas asegurado de que puedes iniciar sesión, cambia toda la información de tu cuenta por información falsificada. La razón de esto es que muchos sitios conservarán la información que tenías anteriormente incluso después de eliminar la cuenta. La esperanza es que sobrescriban la información anterior con los datos más recientes que hayas introducido. Sin embargo, no hay garantía de que no haya copias de seguridad con la información anterior.

Para el correo electrónico de la cuenta, crea una nueva cuenta de correo electrónico alternativa a través de tu proveedor de elección o crea un alias usando un [servicio de alias de correo electrónico](../email-aliasing.md). Puedes eliminar tu dirección de correo electrónico alternativa una vez que hayas terminado. Recomendamos no usar proveedores de correo electrónico temporales, ya que a menudo es posible reactivar los correos temporales.

### Eliminar

Puedes consultar [JustDeleteMe](https://justdeleteme.xyz) para obtener instrucciones sobre cómo eliminar la cuenta de un servicio específico. Algunos sitios tendrán amablemente una opción «Eliminar cuenta», mientras que otros llegarán hasta obligarte a hablar con un agente de soporte. El proceso de eliminación puede variar de un sitio a otro, siendo la eliminación de cuentas imposible en algunos.

Para los servicios que no permiten la eliminación de cuentas, lo mejor que puedes hacer es falsificar toda tu información como se mencionó anteriormente y reforzar la seguridad de la cuenta. Para ello, activa [MFA](../multi-factor-authentication.md) y cualquier función de seguridad adicional que se ofrezca. Asimismo, cambia la contraseña por una generada aleatoriamente que tenga el tamaño máximo permitido (un [gestor de contraseñas](../passwords.md) puede ser útil para esto).

Si estás satisfecho de que toda la información que te importa ha sido eliminada, puedes olvidar con seguridad esta cuenta. Si no, podría ser una buena idea mantener las credenciales almacenadas con tus otras contraseñas y volver a iniciar sesión ocasionalmente para restablecer la contraseña.

Incluso cuando puedas eliminar una cuenta, no hay garantía de que toda tu información sea eliminada. De hecho, algunas empresas están obligadas por ley a conservar cierta información, particularmente cuando está relacionada con transacciones financieras. Está mayormente fuera de tu control lo que le ocurre a tus datos cuando se trata de sitios web y servicios en la nube.

## Evitar nuevas cuentas

Como dice el viejo refrán, «más vale prevenir que curar». Cada vez que sientas la tentación de registrarte en una nueva cuenta, pregúntate: «¿De verdad necesito esto? ¿Puedo lograr lo que necesito sin una cuenta?». A menudo puede ser mucho más difícil eliminar una cuenta que crearla. Y incluso después de eliminar o cambiar la información de tu cuenta, podría quedar una versión en caché de un tercero —como el [Internet Archive](https://archive.org). ¡Evita la tentación cuando puedas —tu yo futuro te lo agradecerá!
