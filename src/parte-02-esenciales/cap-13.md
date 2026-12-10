---
fuente: "upstream/privacyguides.org/docs/basics/email-security.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_titulo: "Por qué el correo electrónico no es la mejor opción para la privacidad y la seguridad"
titulo: "Seguridad del correo electrónico"
icon: material/email
descripcion: El correo electrónico es inseguro de muchas formas, y estas son algunas de las razones por las que no es nuestra primera opción para comunicaciones seguras.
---

<!--
SPDX-FileCopyrightText: 2020-2026 Jonah Aragon
SPDX-FileCopyrightText: 2020-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

El correo electrónico es una forma de comunicación insegura por defecto. Puedes mejorar la seguridad de tu correo electrónico con herramientas como OpenPGP, que añaden cifrado de extremo a extremo a tus mensajes, pero OpenPGP todavía tiene una serie de inconvenientes en comparación con el cifrado en otras aplicaciones de mensajería.

Como resultado, el correo electrónico se usa mejor para recibir correos transaccionales (como notificaciones, correos de verificación, restablecimientos de contraseña, etc.) de los servicios en los que te registras en línea, no para comunicarte con otras personas.

## Visión general del cifrado del correo electrónico

La forma estándar de añadir cifrado de extremo a extremo a los correos entre diferentes proveedores de correo es mediante OpenPGP. Hay diferentes implementaciones del estándar OpenPGP, siendo las más comunes [GnuPG](../encryption.md#gnu-privacy-guard) y [OpenPGP.js](https://openpgpjs.org).

 Incluso si usas OpenPGP, no admite [secreto hacia adelante](https://es.wikipedia.org/wiki/Secreto_hacia_adelante), lo que significa que si la clave privada tuya o del destinatario del mensaje es robada en algún momento, todos los mensajes anteriores cifrados con ella quedarán expuestos. Por eso recomendamos [aplicaciones de mensajería instantánea](../real-time-communication.md) que implementen secreto hacia adelante frente al correo electrónico para comunicaciones persona a persona siempre que sea posible.

Hay otro estándar popular en el ámbito empresarial llamado [S/MIME](https://es.wikipedia.org/wiki/S/MIME), sin embargo requiere un certificado emitido por una [Autoridad Certificadora](https://es.wikipedia.org/wiki/Autoridad_de_certificaci%C3%B3n) (no todas emiten certificados S/MIME, y a menudo se requiere un pago anual). En algunos casos es más usable que PGP porque tiene soporte en aplicaciones de correo populares y convencionales como Apple Mail, [Google Workplace](https://support.google.com/a/topic/9061730) y [Outlook](https://support.office.com/article/encrypt-messages-by-using-s-mime-in-outlook-on-the-web-878c79fc-7088-4b39-966f-14512658f480). Sin embargo, S/MIME no resuelve el problema de la falta de secreto hacia adelante, y no es particularmente más seguro que PGP.

## ¿Qué es el estándar Web Key Directory?

El estándar [Web Key Directory (WKD)](https://wiki.gnupg.org/WKD) permite a los clientes de correo electrónico descubrir la clave OpenPGP de otros buzones, incluso los alojados en un proveedor diferente. Los clientes de correo que admiten WKD pedirán al servidor del destinatario una clave basándose en el nombre de dominio de la dirección de correo. Por ejemplo, si enviaras un correo a `jonah@privacyguides.org`, tu cliente de correo preguntaría a `privacyguides.org` por la clave OpenPGP de Jonah, y si `privacyguides.org` tiene una clave para esa cuenta, tu mensaje se cifraría automáticamente.

Además de los [clientes de correo que recomendamos](../email-clients.md) que admiten WKD, algunos proveedores de correo web también lo admiten. Que *tu propia* clave se publique en WKD para que otros la usen depende de la configuración de tu dominio. Si usas un [proveedor de correo](../email.md#servicios-compatibles-con-openpgp) que admita WKD, como Proton Mail o Mailbox Mail, pueden publicar tu clave OpenPGP en su dominio por ti.

Si usas tu propio dominio personalizado, necesitarás configurar WKD por separado. Si controlas tu nombre de dominio, puedes configurar WKD independientemente de tu proveedor de correo. Una forma fácil de hacerlo es usar la función «[WKD as a Service](https://keys.openpgp.org/about/usage#wkd-as-a-service)» del servidor `keys.openpgp.org`: configura un registro CNAME en el subdominio `openpgpkey` de tu dominio apuntando a `wkd.keys.openpgp.org`, y luego sube tu clave a [keys.openpgp.org](https://keys.openpgp.org). Alternativamente, puedes [alojar tú mismo WKD en tu propio servidor web](https://wiki.gnupg.org/WKDHosting).

Si usas un dominio compartido de un proveedor que no admite WKD, como `@gmail.com`, no podrás compartir tu clave OpenPGP con otros mediante este método.

### ¿Qué clientes de correo admiten cifrado de extremo a extremo?

Los proveedores de correo que te permiten usar protocolos de acceso estándar como IMAP y SMTP pueden usarse con cualquiera de los [clientes de correo que recomendamos](../email-clients.md). Dependiendo del método de autenticación, esto puede dar lugar a una seguridad disminuida si el proveedor o el cliente de correo no admiten [OAuth](cap-05.md#iniciar-sesion-con-oauth) o una aplicación puente, ya que la autenticación multifactor no es posible con autenticación de contraseña en texto plano.

### ¿Cómo protejo mis claves privadas?

Una tarjeta inteligente (como una [YubiKey](https://support.yubico.com/hc/articles/360013790259-Using-Your-YubiKey-with-OpenPGP) o [Nitrokey](../security-keys.md#nitrokey)) funciona recibiendo un mensaje de correo cifrado desde un dispositivo (teléfono, tableta, ordenador, etc.) que ejecuta un cliente de correo/webmail. El mensaje es entonces descifrado por la tarjeta inteligente y el contenido descifrado es enviado de vuelta al dispositivo.

Es ventajoso que el descifrado ocurra en la tarjeta inteligente para evitar exponer posiblemente tu clave privada a un dispositivo comprometido.

## Visión general de los metadatos del correo electrónico

Los metadatos del correo electrónico se almacenan en la [cabecera del mensaje](https://es.wikipedia.org/wiki/Correo_electr%C3%B3nico#Cabecera_del_mensaje) del correo y incluyen algunas cabeceras visibles que quizás hayas visto, como `Para` (To), `De` (From), `Cc`, `Fecha` (Date) y `Asunto` (Subject). También hay una serie de cabeceras ocultas incluidas por muchos clientes y proveedores de correo que pueden revelar información sobre tu cuenta.

El software cliente puede usar los metadatos del correo para mostrar quién envió un mensaje y a qué hora se recibió. Los servidores pueden usarlos para determinar dónde debe enviarse un mensaje de correo, entre [otros fines](https://es.wikipedia.org/wiki/Correo_electr%C3%B3nico#Cabecera_del_mensaje) que no siempre son transparentes.

### ¿Quién puede ver los metadatos del correo electrónico?

Los metadatos del correo están protegidos de observadores externos con [TLS oportunista](https://es.wikipedia.org/wiki/TLS_oportunista), pero aun así pueden ser vistos por tu software de cliente de correo (o webmail) y por cualquier servidor que retransmita el mensaje desde ti hasta cualquier destinatario, incluido tu proveedor de correo. A veces los servidores de correo también usarán servicios de terceros para protegerse contra el spam, que generalmente también tienen acceso a tus mensajes.

### ¿Por qué los metadatos no pueden tener cifrado de extremo a extremo?

Los metadatos del correo son cruciales para la funcionalidad más básica del correo electrónico (de dónde vino y a dónde tiene que ir). El cifrado de extremo a extremo no se incluyó en los protocolos estándar de correo originalmente, sino que requiere software adicional como OpenPGP. Debido a que los mensajes OpenPGP todavía tienen que funcionar con los proveedores de correo tradicionales, no puede cifrar algunos de estos metadatos del correo necesarios para identificar a las partes que se comunican. Eso significa que, incluso usando OpenPGP, los observadores externos pueden ver mucha información sobre tus mensajes, como a quién escribes, cuándo escribes, etc.
