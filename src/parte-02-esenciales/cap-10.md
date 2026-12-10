---
fuente: "upstream/privacyguides.org/docs/security-keys.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Claves de seguridad"
icon: material/key-chain
descripcion: Estas claves de seguridad proporcionan una forma de autenticación inmune al phishing para las cuentas que la admiten.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

Una **clave de seguridad** física añade una capa de protección muy robusta a tus cuentas en línea. En comparación con las [aplicaciones autenticadoras](cap-09-anexo.md), el protocolo de clave de seguridad [FIDO2](cap-09.md#fido-fast-identity-online) es inmune al phishing, y no puede ser comprometida sin la posesión física de la propia clave. Muchos servicios admiten FIDO2/WebAuthn como opción de autenticación multifactor para asegurar tu cuenta, y algunos servicios te permiten usar una clave de seguridad como un autenticador único robusto con autenticación sin contraseña.

## Yubico Security Key

<div class="admonition recommendation" markdown>

<figure markdown="span">
  ![Serie Security Key de Yubico](assets/images/security-keys/yubico-security-key.webp){ width="315" }
</figure>

La serie **Yubico Security Key** es la clave de seguridad hardware con certificación FIDO Nivel 2 más rentable[^1]. Admite FIDO2/WebAuthn y FIDO Universal 2nd Factor (U2F), y funciona directamente con la mayoría de los servicios que admiten una clave de seguridad como segundo factor, así como con muchos gestores de contraseñas.

[:octicons-home-16: Página principal](https://yubico.com/products/security-key){ .md-button .md-button--primary }
[:octicons-eye-16:](https://yubico.com/support/terms-conditions/privacy-notice){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.yubico.com){ .card-link title="Documentación" }

</details>

</div>

Estas claves están disponibles en variantes USB-C y USB-A, y ambas opciones admiten NFC para su uso con un dispositivo móvil.

Esta clave proporciona solo funcionalidad FIDO2 básica, pero para la mayoría de la gente eso es todo lo que necesitarás. Algunas características notables que la serie Security Key **no** tiene incluyen:

- [Yubico Authenticator](https://yubico.com/products/yubico-authenticator)
- Soporte de tarjeta inteligente CCID (compatible con PIV)
- OpenPGP

Si necesitas alguna de esas características, deberías considerar su serie [YubiKey](#yubikey) de gama superior en su lugar.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

El firmware de las Security Keys de Yubico no es actualizable. Si quieres características en versiones de firmware más recientes, o si hay una vulnerabilidad en la versión de firmware que estás usando, tendrías que comprar una clave nueva.

</div>

## YubiKey

<div class="admonition recommendation" markdown>

<figure markdown="span">
  ![YubiKeys](assets/images/security-keys/yubikey.png){ width="400" }
</figure>

La serie **YubiKey** de Yubico está entre las claves de seguridad más populares con Certificación FIDO Nivel 2[^1]. La **Serie YubiKey 5** tiene una amplia gama de características como FIDO2/WebAuthn y FIDO U2F, autenticación [TOTP y HOTP](https://developers.yubico.com/OATH), [Personal Identity Verification (PIV)](https://developers.yubico.com/PIV) y [OpenPGP](https://developers.yubico.com/PGP).

[:octicons-home-16: Página principal](https://yubico.com/products/yubikey-5-overview){ .md-button .md-button--primary }
[:octicons-eye-16:](https://yubico.com/support/terms-conditions/privacy-notice){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.yubico.com){ .card-link title="Documentación" }

</details>

</div>

La [tabla comparativa](https://yubico.com/store/compare) muestra cómo se comparan las YubiKeys entre sí y con la serie [Security Key](#yubico-security-key) de Yubico en términos de características y otras especificaciones. Una de las ventajas de la serie YubiKey es que una sola clave puede hacer casi todo lo que podrías esperar de una clave de seguridad hardware. Te animamos a hacer su [cuestionario](https://yubico.com/quiz) antes de comprar para asegurarte de que eliges la clave de seguridad adecuada.

Las YubiKeys se pueden programar usando el [YubiKey Manager](https://yubico.com/support/download/yubikey-manager) o las [YubiKey Personalization Tools](https://yubico.com/support/download/yubikey-personalization-tools). Para gestionar códigos TOTP, puedes usar el [Yubico Authenticator](https://yubico.com/products/yubico-authenticator). Todos los clientes de Yubico son de código abierto.

Para los modelos que [admiten HOTP y TOTP](https://support.yubico.com/hc/articles/360013790319-How-many-accounts-can-I-register-my-YubiKey-with), los secretos se almacenan cifrados en la clave y nunca se exponen a los dispositivos a los que se conectan. Una vez que se proporciona una semilla (secreto compartido) al Yubico Authenticator, solo dará los códigos de seis dígitos, pero nunca la semilla. Este modelo de seguridad ayuda a limitar lo que un atacante puede hacer si compromete uno de los dispositivos que ejecutan el Yubico Authenticator y hace que la YubiKey sea resistente a un atacante físico.

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

El firmware de YubiKey no es actualizable. Si quieres características en versiones de firmware más recientes, o si hay una vulnerabilidad en la versión de firmware que estás usando, tendrías que comprar una clave nueva.

</div>

## Nitrokey

<div class="admonition recommendation" markdown>

<figure markdown="span">
  ![Nitrokey](assets/images/security-keys/nitrokey.jpg){ width="300" }
</figure>

**Nitrokey** tiene una clave de seguridad rentable capaz de FIDO2/WebAuthn y FIDO U2F llamada **Nitrokey Passkey**. Para soporte de características como PIV, OpenPGP y autenticación TOTP y HOTP, necesitas comprar una de sus otras claves como la **Nitrokey 3**. Actualmente, solo la **Nitrokey 3A Mini** tiene [Certificación FIDO Nivel 1](https://nitrokey.com/news/2024/nitrokey-3a-mini-receives-official-fido2-certification).

[:octicons-home-16: Página principal](https://nitrokey.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://nitrokey.com/data-privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.nitrokey.com){ .card-link title="Documentación" }

</details>

</div>

La [tabla comparativa](https://nitrokey.com/products/nitrokeys#:~:text=The%20Nitrokey%20Family) muestra cómo se comparan los diferentes modelos de Nitrokey entre sí en términos de características y otras especificaciones. Consulta la [documentación](https://docs.nitrokey.com/nitrokeys/features) de Nitrokey para más detalles sobre las características disponibles en tu Nitrokey.

Los modelos de Nitrokey se pueden configurar usando la [Nitrokey app](https://nitrokey.com/download).

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

A partir de Nitrokey 3, los secretos HOTP y TOTP se cifran adicionalmente en reposo. Los dispositivos Nitrokey más antiguos como Nitrokey Pro 2 y Nitrokey Storage 2 no cifran los secretos OTP en reposo, lo que hace que los secretos OTP en estos dispositivos sean potencialmente vulnerables a ataques físicos.

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Requisitos mínimos

- Debe usar módulos de seguridad hardware de alta calidad y resistentes a manipulaciones.
- Debe admitir la especificación FIDO2 más reciente.
- No debe permitir la extracción de claves privadas.
- Los dispositivos que cuesten más de 35 $ deben admitir el manejo de OpenPGP y S/MIME.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que nos gustaría ver en el proyecto perfecto en esta categoría. Nuestras recomendaciones pueden no incluir toda o parte de esta funcionalidad, pero las que sí la incluyen pueden clasificarse más arriba que otras en esta página.

- Debería estar disponible en formato USB-C.
- Debería estar disponible con NFC.
- Debería admitir el almacenamiento de secretos TOTP.
- Debería admitir actualizaciones de firmware seguras.

[^1]: Algunos gobiernos u otras organizaciones pueden requerir una clave con certificación de Nivel 2, pero la mayoría de la gente no tiene que preocuparse por esta distinción.
