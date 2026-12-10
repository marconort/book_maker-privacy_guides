---
fuente: "upstream/privacyguides.org/docs/basics/multi-factor-authentication.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Autenticación multifactor"
icon: material/two-factor-authentication
descripcion: La MFA es un mecanismo de seguridad crítico para asegurar tus cuentas en línea, pero algunos métodos son más robustos que otros.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

La **Autenticación Multifactor** (**MFA**) es un mecanismo de seguridad que requiere pasos adicionales más allá de introducir tu nombre de usuario (o correo electrónico) y contraseña. El método más común son los códigos de tiempo limitado que podrías recibir por SMS o desde una aplicación.

Normalmente, si un pirata informático (o adversario) es capaz de averiguar tu contraseña, entonces obtendría acceso a la cuenta a la que pertenece esa contraseña. Una cuenta con MFA obliga al pirata a tener tanto la contraseña (algo que *sabes*) como un dispositivo que posees (algo que *tienes*), como tu teléfono.

Los métodos de MFA varían en seguridad, pero se basan en la premisa de que cuanto más difícil sea para un atacante obtener acceso a tu método de MFA, mejor. Ejemplos de métodos de MFA (de más débil a más robusto) incluyen SMS, códigos por correo electrónico, notificaciones push de aplicaciones, TOTP, Yubico OTP y FIDO.

## Comparación de métodos de MFA

### MFA por SMS o correo electrónico

Recibir códigos OTP vía SMS o correo electrónico es una de las formas más débiles de asegurar tus cuentas con MFA. Obtener un código por correo electrónico o SMS resta valor a la idea de «algo que *tienes*», porque hay varias formas en que un pirata informático podría [hacerse con tu número de teléfono](https://es.wikipedia.org/wiki/Fraude_de_intercambio_de_SIM) o acceder a tu correo electrónico sin tener acceso físico a ninguno de tus dispositivos. Si una persona no autorizada obtuviera acceso a tu correo electrónico, podría usar ese acceso tanto para restablecer tu contraseña como para recibir el código de autenticación, dándole acceso completo a tu cuenta.

### Notificaciones push

La MFA por notificación push toma la forma de un mensaje enviado a una aplicación en tu teléfono pidiéndote que confirmes nuevos inicios de sesión en cuentas. Este método es mucho mejor que SMS o correo electrónico, ya que un atacante típicamente no podría obtener estas notificaciones push sin tener ya un dispositivo con sesión iniciada, lo que significaría que tendrían que comprometer primero uno de tus otros dispositivos.

Todos cometemos errores, y existe el riesgo de que aceptes la solicitud de inicio de sesión por accidente. Las autorizaciones de inicio de sesión por notificación push típicamente Football se envían a *todos* tus dispositivos a la vez, ampliando la disponibilidad del código MFA si tienes muchos dispositivos.

La seguridad de la MFA por notificación push depende tanto de la calidad de la aplicación, del componente del servidor y de la confianza en el desarrollador que la produce. Instalar una aplicación también puede requerirte aceptar permisos invasivos que otorgan acceso a otros datos en tu dispositivo. Una aplicación individual también requiere que tengas una aplicación específica para cada servicio, que puede no requerir contraseña para abrirse, a diferencia de una buena aplicación generadora de TOTP.

### Contraseña de un solo uso basada en el tiempo (TOTP)

TOTP es una de las formas más comunes de MFA disponibles. Cuando configuras TOTP, generalmente se te pide que escanees un [Código QR](https://es.wikipedia.org/wiki/C%C3%B3digo_QR) que establece un «[secreto compartido](https://es.wikipedia.org/wiki/Secreto_compartido)» con el servicio que pretendes usar. El secreto compartido se asegura dentro de los datos de la aplicación autenticadora, y a veces está protegido por una contraseña.

El código de tiempo limitado se deriva entonces del secreto compartido y de la hora actual. Como el código solo es válido durante un corto período de tiempo, sin acceso al secreto compartido, un adversario no puede generar nuevos códigos.

Si tienes una clave de seguridad hardware con soporte TOTP (como una YubiKey con [Yubico Authenticator](https://yubico.com/products/yubico-authenticator)), recomendamos que almacenes tus «secretos compartidos» en el hardware. El hardware como la YubiKey fue desarrollado con la intención de hacer que el «secreto compartido» sea difícil de extraer y copiar. Una YubiKey tampoco está conectada a internet, a diferencia de un teléfono con una aplicación TOTP.

A diferencia de [WebAuthn](#fido-fast-identity-online), TOTP no ofrece protección contra ataques de [phishing](https://es.wikipedia.org/wiki/Phishing) o de reutilización. Si un adversario obtiene un código válido de ti, puede usarlo tantas veces como quiera hasta que expire (generalmente 60 segundos).

Un adversario podría configurar un sitio web para imitar un servicio oficial en un intento de engañarte para que proporciones tu nombre de usuario, contraseña y código TOTP actual. Si el adversario utiliza entonces esas credenciales registradas, podría iniciar sesión en el servicio real y secuestrar la cuenta.

Aunque no es perfecto, TOTP es lo suficientemente seguro para la mayoría de la gente, y cuando no se admiten las [claves de seguridad hardware](cap-10.md), las [aplicaciones autenticadoras](cap-09-anexo.md) siguen siendo una buena opción.

### Claves de seguridad hardware

La YubiKey almacena datos en un chip de estado sólido resistente a manipulaciones que es [imposible de acceder](https://security.stackexchange.com/a/245772) de forma no destructiva sin un proceso costoso y un laboratorio forense.

Estas claves son generalmente multifunción y proporcionan una serie de métodos para autenticarse. A continuación se muestran los más comunes.

#### Yubico OTP

Yubico OTP es un protocolo de autenticación típicamente implementado en claves de seguridad hardware. Cuando decides usar Yubico OTP, la clave generará un ID público, un ID privado y una Clave Secreta que luego se carga en el servidor Yubico OTP.

Al iniciar sesión en un sitio web, todo lo que necesitas hacer es tocar físicamente la clave de seguridad. La clave de seguridad emulará un teclado e imprimirá una contraseña de un solo uso en el campo de contraseña.

El servicio reenviará entonces la contraseña de un solo uso al servidor Yubico OTP para su validación. Un contador se incrementa tanto en la clave como en el servidor de validación de Yubico. El OTP solo se puede usar una vez, y cuando ocurre una autenticación exitosa, el contador se incrementa, lo que impide la reutilización del OTP. Yubico proporciona un [documento detallado](https://developers.yubico.com/OTP/OTPs_Explained.html) sobre el proceso.

<figure markdown>
  ![Yubico OTP](../assets/images-localized/multi-factor-authentication/yubico-otp.png)
</figure>

Hay algunas ventajas y desventajas al usar Yubico OTP en comparación con TOTP.

El servidor de validación de Yubico es un servicio basado en la nube, y estás depositando confianza en Yubico de que almacenan los datos de forma segura y no te perfilan. El ID público asociado con Yubico OTP se reutiliza en cada sitio web y podría ser otra vía para que terceros te perfilen. Al igual que TOTP, Yubico OTP no proporciona resistencia al phishing.

Si tu modelo de amenazas requiere que tengas diferentes identidades en diferentes sitios web, **no** uses Yubico OTP con la misma clave de seguridad hardware en esos sitios web, ya que el ID público es único para cada clave de seguridad.

#### FIDO (Fast IDentity Online)

[FIDO](https://es.wikipedia.org/wiki/FIDO_Alliance) incluye una serie de estándares; primero existió [U2F](https://es.wikipedia.org/wiki/Universal_2nd_Factor) y luego [FIDO2](https://es.wikipedia.org/wiki/Proyecto_FIDO2), que incluye el estándar web [WebAuthn](https://es.wikipedia.org/wiki/WebAuthn).

U2F y FIDO2 se refieren al [Protocolo Cliente a Autenticador](https://es.wikipedia.org/wiki/Protocolo_Cliente_a_Autenticador), que es el protocolo entre la clave de seguridad y el ordenador, como un portátil o un teléfono. Complementa a WebAuthn, que es el componente utilizado para autenticarse con el sitio web (la «Parte Confiable») en el que estás intentando iniciar sesión.

WebAuthn es la forma más segura y privada de autenticación de segundo factor. Aunque la experiencia de autenticación es similar a Yubico OTP, la clave no imprime una contraseña de un solo uso ni valida con un servidor de terceros. En su lugar, utiliza [criptografía de clave pública](https://es.wikipedia.org/wiki/Criptograf%C3%ADa_de_clave_p%C3%BAblica) para la autenticación.

<figure markdown>
  ![FIDO](../assets/images-localized/multi-factor-authentication/fido.png)
</figure>

Cuando creas una cuenta, la clave pública se envía al servicio; entonces, cuando inicias sesión, el servicio te pedirá que «firmes» algunos datos con tu clave privada. El beneficio de esto es que el servicio nunca almacena datos de contraseña, por lo que no hay nada que un adversario pueda robar.

Esta presentación trata la historia de la autenticación por contraseña, los escollos (como la reutilización de contraseñas) y los estándares para FIDO2 y [WebAuthn](https://webauthn.guide):

- [Cómo FIDO2 y WebAuthn detienen los robos de cuentas](https://youtu.be/aMo4ZlWznao) <small>(YouTube)</small>

FIDO2 y WebAuthn tienen propiedades de seguridad y privacidad superiores en comparación con cualquier otro método de MFA.

Típicamente, para servicios web se usa con WebAuthn, que es parte de las [recomendaciones del W3C](https://es.wikipedia.org/wiki/Consorcio_World_Wide_Web#Recomendaci%C3%B3n_del_W3C_(REC)). Utiliza autenticación de clave pública y es más seguro que los secretos compartidos usados en los métodos Yubico OTP y TOTP, ya que incluye el nombre de origen (normalmente, el nombre de dominio) durante la autenticación. Se proporciona atestación para protegerte de ataques de phishing, ya que te ayuda a determinar que estás usando el servicio auténtico y no una copia falsa.

A diferencia de Yubico OTP, WebAuthn no utiliza ningún ID público, por lo que la clave **no** es identificable en diferentes sitios web. Tampoco utiliza ningún servidor en la nube de terceros para la autenticación. Toda la comunicación se completa entre la clave y el sitio web en el que estás iniciando sesión. FIDO también utiliza un contador que se incrementa tras su uso para evitar la reutilización de sesiones y las claves clonadas.

Si un sitio web o servicio admite WebAuthn para la autenticación, se recomienda encarecidamente que lo uses frente a cualquier otra forma de MFA.

## Recomendaciones generales

Tenemos estas recomendaciones generales:

### ¿Qué método debería usar?

Al configurar tu método de MFA, ten en cuenta que solo es tan seguro como tu método de autenticación más débil que uses. Esto significa que es importante que solo uses el mejor método de MFA disponible. Por ejemplo, si ya estás usando TOTP, deberías desactivar la MFA por correo electrónico y SMS. Si ya estás usando FIDO2/WebAuthn, no deberías estar usando Yubico OTP o TOTP en tu cuenta.

### Copias de seguridad

Siempre deberías tener copias de seguridad para tu método de MFA. Las claves de seguridad hardware pueden perderse, ser robadas o simplemente dejar de funcionar con el tiempo. Se recomienda que tengas un par de claves de seguridad hardware con el mismo acceso a tus cuentas en lugar de solo una.

Al usar TOTP con una aplicación autenticadora, asegúrate de hacer una copia de seguridad de tus claves de recuperación o de la propia aplicación, o de copiar los «secretos compartidos» a otra instancia de la aplicación en un teléfono diferente o a un contenedor cifrado (por ejemplo, [VeraCrypt](cap-44.md#veracrypt-disco)).

### Configuración inicial

Al comprar una clave de seguridad, es importante que cambies las credenciales predeterminadas, configures la protección por contraseña para la clave y habilites la confirmación táctil si tu clave la admite. Productos como la YubiKey tienen múltiples interfaces con credenciales separadas para cada una de ellas, por lo que deberías revisar cada interfaz y configurar la protección también.

### Correo electrónico y SMS

Si tienes que usar correo electrónico para MFA, asegúrate de que la propia cuenta de correo electrónico esté asegurada con un método de MFA adecuado.

Si usas MFA por SMS, usa un operador que no cambiará tu número de teléfono a una nueva tarjeta SIM sin acceso a la cuenta, o usa un número VoIP dedicado de un proveedor con seguridad similar para evitar un [ataque de intercambio de SIM](https://es.wikipedia.org/wiki/Fraude_de_intercambio_de_SIM).

[Herramientas de MFA que recomendamos](cap-09-anexo.md){ .md-button }

## Más lugares donde configurar MFA

Más allá de asegurar tus inicios de sesión en sitios web, la autenticación multifactor se puede usar para asegurar tus inicios de sesión locales, claves SSH o incluso bases de datos de contraseñas.

### macOS

macOS tiene [soporte nativo](https://support.apple.com/guide/deployment/intro-to-smart-card-integration-depd0b888248/web) para la autenticación con tarjetas inteligentes (PIV). Si tienes una tarjeta inteligente o una clave de seguridad hardware que admita la interfaz PIV, como la YubiKey, te recomendamos que sigas la documentación de tu proveedor de tarjeta inteligente o clave de seguridad hardware y configures la autenticación de segundo factor para tu ordenador macOS.

Yubico tiene una guía [Usar tu YubiKey como tarjeta inteligente en macOS](https://support.yubico.com/hc/articles/360016649059) que puede ayudarte a configurar tu YubiKey en macOS.

Después de que tu tarjeta inteligente/clave de seguridad esté configurada, recomendamos ejecutar este comando en el Terminal:

```text
sudo defaults write /Library/Preferences/com.apple.loginwindow DisableFDEAutoLogin -bool YES
```

El comando evitará que un adversario eluda la MFA cuando el ordenador arranque.

### Linux

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Si el nombre de host de tu sistema cambia (como debido a DHCP), no podrías iniciar sesión. Es vital que configures un nombre de host adecuado para tu ordenador antes de seguir esta guía.

</div>

El módulo `pam_u2f` en Linux puede proporcionar autenticación de dos factores para iniciar sesión en la mayoría de las distribuciones Linux populares. Si tienes una clave de seguridad hardware que admita U2F, puedes configurar la autenticación MFA para tu inicio de sesión. Yubico tiene una guía [Guía de inicio de sesión en Ubuntu Linux - U2F](https://support.yubico.com/s/article/Ubuntu-Linux-login-guide-U2F) que debería funcionar en cualquier distribución. Sin embargo, los comandos del gestor de paquetes —como `apt-get`— y los nombres de paquetes pueden diferir. Esta guía **no** se aplica a Qubes OS.

### Qubes OS

Qubes OS tiene soporte para autenticación de desafío-respuesta con YubiKeys. Si tienes una YubiKey con soporte de autenticación de desafío-respuesta, echa un vistazo a la [documentación de YubiKey de Qubes OS](https://qubes-os.org/doc/yubikey) si quieres configurar MFA en Qubes OS.

### SSH

#### Claves de seguridad hardware

La MFA para SSH se puede configurar usando varios métodos de autenticación diferentes que son populares entre las claves de seguridad hardware. Recomendamos que consultes la [documentación](https://developers.yubico.com/SSH) de Yubico sobre cómo configurar esto.

#### TOTP

La MFA para SSH también se puede configurar usando TOTP. DigitalOcean ha proporcionado un tutorial [Cómo configurar la autenticación multifactor para SSH en Ubuntu 20.04](https://digitalocean.com/community/tutorials/how-to-set-up-multi-factor-authentication-for-ssh-on-ubuntu-20-04). La mayoría de las cosas deberían ser iguales independientemente de la distribución; sin embargo, los comandos del gestor de paquetes —como `apt-get`— y los nombres de paquetes pueden diferir.

### KeePass (y KeePassXC)

Las bases de datos de KeePass y KeePassXC se pueden asegurar usando HOTP o desafío-respuesta como segundo factor de autenticación. Yubico ha proporcionado un documento para KeePass [Usar tu YubiKey con KeePass](https://support.yubico.com/hc/articles/360013779759-Using-Your-YubiKey-with-KeePass) y también hay uno en el sitio web de [KeePassXC](https://keepassxc.org/docs/#faq-yubikey-2fa).
