---
fuente: "upstream/privacyguides.org/docs/encryption.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_title: "Software de cifrado recomendado: VeraCrypt, Cryptomator y OpenPGP - Privacy Guides"
title: "Software de cifrado"
icon: material/file-lock
description: El cifrado de datos es la única forma de controlar quién puede acceder a ellos. Estas herramientas te permiten cifrar tus correos electrónicos y cualquier otro archivo.
cover: encryption.webp
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

El **cifrado** es la única forma segura de controlar quién puede acceder a tus datos. Si actualmente no utilizas software de cifrado para tu disco duro, correos electrónicos o archivos, deberías elegir una de las opciones que proponemos aquí.

## Multiplataforma

Las opciones que se listan aquí están disponibles en múltiples plataformas y son ideales para crear copias de seguridad cifradas de tus datos.

### Cryptomator (Nube)

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

<div class="admonition recommendation" markdown>

![Cryptomator logo](assets/images/encryption-software/cryptomator.svg){ align=right }

**Cryptomator** es una solución de cifrado diseñada para guardar archivos de forma privada en cualquier [:material-server-network: proveedor de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }, eliminando la necesidad de confiar en que no accederán a tus archivos. Te permite crear bóvedas que se almacenan en una unidad virtual, cuyo contenido se cifra y se sincroniza con tu proveedor de almacenamiento en la nube.

[:octicons-home-16: Página principal](https://cryptomator.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://cryptomator.org/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.cryptomator.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/cryptomator){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://cryptomator.org/donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.cryptomator)
- [:simple-appstore: App Store](https://apps.apple.com/app/id1560822163)
- [:simple-android: Android](https://cryptomator.org/android)
- [:fontawesome-brands-windows: Windows](https://cryptomator.org/downloads)
- [:simple-apple: macOS](https://cryptomator.org/downloads)
- [:simple-linux: Linux](https://cryptomator.org/downloads)
- [:simple-flathub: Flathub](https://flathub.org/apps/details/org.cryptomator.Cryptomator)

</details>

</div>

Cryptomator utiliza cifrado AES-256 para cifrar tanto los archivos como los nombres de archivo. Cryptomator no puede cifrar metadatos como las marcas de tiempo de acceso, modificación y creación, ni el número y tamaño de archivos y carpetas.

Cryptomator es gratuito en todas las plataformas de escritorio, así como en iOS en modo «solo lectura». Cryptomator ofrece aplicaciones de pago con funcionalidad completa en iOS y Android. La versión de Android se puede comprar de forma anónima a través de [ProxyStore](https://cryptomator.org/coop/proxystore).

Algunas bibliotecas criptográficas de Cryptomator han sido [auditadas](https://community.cryptomator.org/t/has-there-been-a-security-review-audit-of-cryptomator/44) por Cure53. El alcance de las bibliotecas auditadas incluye: [cryptolib](https://github.com/cryptomator/cryptolib), [cryptofs](https://github.com/cryptomator/cryptofs), [siv-mode](https://github.com/cryptomator/siv-mode) y [cryptomator-objc-cryptor](https://github.com/cryptomator/cryptomator-objc-cryptor). La auditoría no se extendió a [cryptolib-swift](https://github.com/cryptomator/cryptolib-swift), una biblioteca utilizada por Cryptomator para iOS.

La documentación de Cryptomator detalla su [objetivo de seguridad](https://docs.cryptomator.org/en/latest/security/security-target), [arquitectura de seguridad](https://docs.cryptomator.org/en/latest/security/architecture) y [mejores prácticas](https://docs.cryptomator.org/en/latest/security/best-practices) prevista para su uso.

### VeraCrypt (Disco)

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

<div class="admonition recommendation" markdown>

![VeraCrypt logo](assets/images/encryption-software/veracrypt.svg#only-light){ align=right }
![VeraCrypt logo](assets/images/encryption-software/veracrypt-dark.svg#only-dark){ align=right }

**VeraCrypt** es una utilidad gratuita y de código abierto que se utiliza para el cifrado sobre la marcha. Puede crear un disco cifrado virtual dentro de un archivo, cifrar una partición o cifrar todo el dispositivo de almacenamiento con autenticación previa al arranque.

[:octicons-home-16: Página principal](https://veracrypt.fr){ .md-button .md-button--primary }
[:octicons-info-16:](https://veracrypt.fr/en/Documentation.html){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/veracrypt/VeraCrypt){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://veracrypt.fr/en/Donation.html){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://veracrypt.fr/en/Downloads.html)
- [:simple-apple: macOS](https://veracrypt.fr/en/Downloads.html)
- [:simple-linux: Linux](https://veracrypt.fr/en/Downloads.html)

</details>

</div>

VeraCrypt es una bifurcación del proyecto TrueCrypt, ya discontinuado. Según sus desarrolladores, se han implementado mejoras de seguridad y se han abordado los problemas señalados por la auditoría inicial del código de TrueCrypt.

Al cifrar con VeraCrypt, tienes la opción de seleccionar diferentes [funciones hash](https://en.wikipedia.org/wiki/VeraCrypt#Encryption_scheme). Te sugerimos que **únicamente** selecciones [SHA-512](https://en.wikipedia.org/wiki/SHA-512) y te mantengas en el cifrador de bloques [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard).

TrueCrypt ha sido [auditado en varias ocasiones](https://en.wikipedia.org/wiki/TrueCrypt#Security_audits), y VeraCrypt también ha sido [auditado por separado](https://en.wikipedia.org/wiki/VeraCrypt#VeraCrypt_audit).

## Cifrado del sistema operativo

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

Las soluciones de cifrado del sistema operativo integradas generalmente aprovechan funciones de seguridad hardware como un [coprocesador criptográfico seguro](cap-11.md#tpmcoprocesador-criptografico-seguro). Por lo tanto, recomendamos usar las soluciones de cifrado integradas de tu sistema operativo. Para el cifrado multiplataforma, seguimos recomendando las [herramientas multiplataforma](#multiplataforma) para mayor flexibilidad y evitar la dependencia de un único proveedor.

<details class="warning" markdown>

<summary>Apaga los dispositivos cuando no los utilices.</summary>

Apagar tus dispositivos cuando no están en uso proporciona el nivel de seguridad más alto, ya que minimiza la superficie de ataque de tu método de cifrado de disco completo (FDE) al garantizar que no queden claves de cifrado en la memoria.

</details>

### BitLocker

<div class="admonition recommendation" markdown>

![BitLocker logo](assets/images/encryption-software/bitlocker.png){ align=right }

**BitLocker** es la solución de cifrado de volumen completo incluida en Microsoft Windows que utiliza el Módulo de Plataforma Confiable ([TPM](https://learn.microsoft.com/windows/security/information-protection/tpm/how-windows-uses-the-tpm)) para la seguridad basada en hardware.

[:octicons-info-16:](https://learn.microsoft.com/windows/security/information-protection/BitLocker/BitLocker-overview){ .card-link title="Documentación" }

</details>

</div>

BitLocker está [oficialmente soportado](https://support.microsoft.com/en-us/windows/bitlocker-overview-44c0c61c-989d-4a69-8822-b95cd49b1bbf) en las ediciones Pro, Enterprise y Education de Windows. La edición Home solo admite el cifrado automático de [dispositivo](https://support.microsoft.com/en-us/windows/device-encryption-in-windows-cf7e2b6f-3e70-4882-9532-18633605b7df) y debe cumplir requisitos de hardware específicos. Si utilizas la edición Home, te recomendamos [actualizar a Pro](https://support.microsoft.com/en-us/windows/upgrade-windows-home-to-windows-pro-ef34d520-e73f-3198-c525-d1a218cc2818), lo cual se puede hacer sin reinstalar Windows ni perder tus archivos.

Las ediciones Pro y superiores también admiten la función más segura de prearranque [TPM+PIN](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/faq#what-is-the-difference-between-a-tpm-owner-password--recovery-password--recovery-key--pin--enhanced-pin--and-startup-key), configurada a través de los [ajustes de directiva de grupo](cap-19-anexo.md#cifrado-de-unidad-bitlocker) adecuados. El PIN tiene límite de intentos y el TPM entrará en pánico y bloqueará el acceso a la clave de cifrado, de forma permanente o durante un período de tiempo, si alguien intenta acceder por fuerza bruta.

</details>

### FileVault

<div class="admonition recommendation" markdown>

![FileVault logo](assets/images/encryption-software/filevault.png){ align=right }

**FileVault** es la solución de cifrado de volumen sobre la marcha integrada en macOS. FileVault aprovecha las [capacidades de seguridad hardware](cap-20.md#seguridad-hardware) presentes en un SoC de Apple Silicon o en el chip de seguridad T2.

[:octicons-info-16:](https://support.apple.com/guide/mac-help/encrypt-mac-data-with-filevault-mh11785/mac){ .card-link title="Documentación" }

</details>

</div>

Te aconsejamos no utilizar tu cuenta de iCloud para la recuperación; en su lugar, deberías almacenar de forma segura una clave de recuperación local en un dispositivo de almacenamiento separado.

### Linux Unified Key Setup

<div class="admonition recommendation" markdown>

![LUKS logo](assets/images/encryption-software/luks.png){ align=right }

**LUKS** es el método predeterminado de cifrado de disco completo (FDE) en Linux. Se puede utilizar para cifrar volúmenes completos, particiones o crear contenedores cifrados.

[:octicons-repo-16: Repositorio](https://gitlab.com/cryptsetup/cryptsetup#what-the-){ .md-button .md-button--primary }
[:octicons-info-16:](https://gitlab.com/cryptsetup/cryptsetup/-/wikis/home){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.com/cryptsetup/cryptsetup){ .card-link title="Código fuente" }

</details>

</div>

<details class="example" markdown>
<summary>Crear y abrir contenedores cifrados</summary>

```bash
dd if=/dev/urandom of=/path-to-file bs=1M count=1024 status=progress
sudo cryptsetup luksFormat /path-to-file
```

#### Abrir contenedores cifrados

Recomendamos abrir contenedores y volúmenes con `udisksctl`, ya que utiliza [Polkit](https://en.wikipedia.org/wiki/Polkit). La mayoría de los gestores de archivos, como los incluidos en los entornos de escritorio más populares, pueden desbloquear archivos cifrados. Herramientas como [udiskie](https://github.com/coldfix/udiskie) pueden ejecutarse en la bandeja del sistema y proporcionar una interfaz de usuario útil.

```bash
udisksctl loop-setup -f /path-to-file
udisksctl unlock -b /dev/loop0
```

</details>

<div class="admonition note" markdown>
<p class="admonition-title">Recuerda hacer copias de seguridad de las cabeceras de volumen</p>

Te recomendamos hacer siempre una [copia de seguridad de las cabeceras LUKS](https://wiki.archlinux.org/title/Dm-crypt/Device_encryption#Backup_and_restore) en caso de un fallo parcial de la unidad. Esto se puede hacer con:

```bash
cryptsetup luksHeaderBackup /dev/device --header-backup-file /mnt/backup/file.img
```

</div>

## Línea de comandos

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }

Las herramientas con interfaz de línea de comandos son útiles para integrar [scripts de shell](https://en.wikipedia.org/wiki/Shell_script).

### Kryptor

<div class="admonition recommendation" markdown>

![Kryptor logo](assets/images/encryption-software/kryptor.png){ align=right }

**Kryptor** es una herramienta gratuita y de código abierto de cifrado y firma de archivos que utiliza algoritmos criptográficos modernos y seguros. Su objetivo es ser una mejor versión de [age](https://github.com/FiloSottile/age) y [Minisign](https://jedisct1.github.io/minisign) para proporcionar una alternativa más sencilla y fácil a GPG.

[:octicons-home-16: Página principal](https://kryptor.co.uk){ .md-button .md-button--primary }
[:octicons-eye-16:](https://kryptor.co.uk/features#privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://kryptor.co.uk/tutorial){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/samuel-lucas6/Kryptor){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://kryptor.co.uk/#donate){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://kryptor.co.uk)
- [:simple-apple: macOS](https://kryptor.co.uk)
- [:simple-linux: Linux](https://kryptor.co.uk)

</details>

</div>

### Tomb

<div class="admonition recommendation" markdown>

![Tomb logo](assets/images/encryption-software/tomb.png){ align=right }

**Tomb** es un envoltorio de shell de línea de comandos para LUKS. Admite esteganografía mediante [herramientas de terceros](https://dyne.org/software/tomb/#advanced-usage).

[:octicons-home-16: Página principal](https://dyne.org/software/tomb){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/dyne/Tomb/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/dyne/Tomb){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://dyne.org/donate){ .card-link title="Contribuir" }

</details>

</div>

## OpenPGP

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }
- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }

OpenPGP a veces es necesario para tareas específicas como firmar y cifrar correos electrónicos digitalmente. PGP tiene muchas funciones y es [complejo](https://latacora.micro.blog/2019/07/16/the-pgp-problem.html), ya que existe desde hace mucho tiempo. Para tareas como firmar o cifrar archivos, te sugerimos las opciones anteriores.

Al cifrar con PGP, tienes la opción de configurar diferentes opciones en tu archivo `gpg.conf`. Te recomendamos mantener las opciones estándar especificadas en la [FAQ de usuario de GnuPG](https://gnupg.org/faq/gnupg-faq.html#new_user_gpg_conf).

<div class="admonition tip" markdown>
<p class="admonition-title">Utiliza los valores predeterminados futuros al generar una clave</p>

Al [generar claves](https://gnupg.org/documentation/manuals/gnupg/Agent-GENKEY.html#Agent-GENKEY) te sugerimos usar el comando `future-default`, ya que esto instruirá a GnuPG para que use criptografía moderna como [Curve25519](https://en.wikipedia.org/wiki/Curve25519#History) y [Ed25519](https://ed25519.cr.yp.to):

```bash
gpg --quick-gen-key alice@example.com future-default
```

</div>

### GNU Privacy Guard

<div class="admonition recommendation" markdown>

![GNU Privacy Guard logo](assets/images/encryption-software/gnupg.svg){ align=right }

**GnuPG** es una alternativa con licencia GPL al conjunto de software criptográfico PGP. GnuPG cumple con [RFC 4880](https://tools.ietf.org/html/rfc4880), que es la especificación actual del IETF para OpenPGP. El proyecto GnuPG ha estado trabajando en un [borrador actualizado](https://datatracker.ietf.org/doc/draft-ietf-openpgp-crypto-refresh) en un intento de modernizar OpenPGP. GnuPG es parte del proyecto de software GNU de la Free Software Foundation y ha recibido una importante [financiación](https://gnupg.org/blog/20220102-a-new-future-for-gnupg.html) del gobierno alemán.

[:octicons-home-16: Página principal](https://gnupg.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://gnupg.org/privacy-policy.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://gnupg.org/documentation/index.html){ .card-link title="Documentación" }
[:octicons-code-16:](https://git.gnupg.org/cgi-bin/gitweb.cgi?p=gnupg.git){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.sufficientlysecure.keychain)
- [:fontawesome-brands-windows: Windows](https://gpg4win.org/download.html)
- [:simple-apple: macOS](https://gpgtools.org)
- [:simple-linux: Linux](https://gnupg.org/download/index.html#binary)

</details>

</div>

### GPG4win

<div class="admonition recommendation" markdown>

![GPG4win logo](assets/images/encryption-software/gpg4win.svg){ align=right }

**GPG4win** es un paquete para Windows de [Intevation y g10 Code](https://gpg4win.org/impressum.html). Incluye [varias herramientas](https://gpg4win.org/about.html) que pueden ayudarte a usar GPG en Microsoft Windows. El proyecto fue iniciado y originalmente [financiado por](https://web.archive.org/web/20190425125223/https://joinup.ec.europa.eu/news/government-used-cryptography) la Oficina Federal de Seguridad de la Información (BSI) de Alemania en 2005.

[:octicons-home-16: Página principal](https://gpg4win.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://gpg4win.org/privacy-policy.html){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://gpg4win.org/documentation.html){ .card-link title="Documentación" }
[:octicons-code-16:](https://git.gnupg.org/cgi-bin/gitweb.cgi?p=gpg4win.git;a=summary){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://gpg4win.org/donate.html){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://gpg4win.org/download.html)

</details>

</div>

### GPG Suite

<div class="admonition recommendation" markdown>

![GPG Suite logo](assets/images/encryption-software/gpgsuite.png){ align=right }

**GPG Suite** proporciona soporte OpenPGP para [Apple Mail](cap-16.md#apple-mail-macos) y otros clientes de correo en macOS.

Te recomendamos echar un vistazo a sus [Primeros pasos](https://gpgtools.tenderapp.com/kb/how-to/first-steps-where-do-i-start-where-do-i-begin-setup-gpgtools-create-a-new-key-your-first-encrypted-email) y a su [Base de conocimientos](https://gpgtools.tenderapp.com/kb) para obtener ayuda.

[:octicons-home-16: Página principal](https://gpgtools.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://gpgtools.org/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://gpgtools.tenderapp.com/kb){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/GPGTools){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-apple: macOS](https://gpgtools.org)

</details>

</div>

Actualmente, GPG Suite [todavía no](https://gpgtools.com/sequoia) tiene una versión estable para macOS Sonoma y posteriores.

### OpenKeychain

<div class="admonition recommendation" markdown>

![OpenKeychain logo](assets/images/encryption-software/openkeychain.svg){ align=right }

**OpenKeychain** es una implementación de GnuPG para Android. A menudo es requerido por clientes de correo como [Thunderbird](cap-16.md#thunderbird), [FairEmail](cap-16.md#fairemail-android) y otras aplicaciones de Android para proporcionar soporte de cifrado.

[:octicons-home-16: Página principal](https://openkeychain.org){ .md-button .md-button--primary }
[:octicons-eye-16:](https://openkeychain.org/help/privacy-policy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://openkeychain.org/faq){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/open-keychain/open-keychain){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=org.sufficientlysecure.keychain)

</details>

</div>

Cure53 completó una [auditoría de seguridad](https://openkeychain.org/openkeychain-3-6) de OpenKeychain 3.6 en octubre de 2015. La auditoría publicada y las soluciones de OpenKeychain a los problemas señalados en la auditoría se pueden encontrar [aquí](https://github.com/open-keychain/open-keychain/wiki/cure53-Security-Audit-2015).

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para poder ofrecer recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

### Requisitos mínimos

- Las aplicaciones de cifrado multiplataforma deben ser de código abierto.
- Las aplicaciones de cifrado de archivos deben admitir el descifrado en Linux, macOS y Windows.
- Las aplicaciones de cifrado de discos externos deben admitir el descifrado en Linux, macOS y Windows.
- Las aplicaciones de cifrado de disco interno (SO) deben ser multiplataforma o estar integradas de forma nativa en el sistema operativo.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que *nos* gustaría ver en el proyecto perfecto de esta categoría. Nuestras recomendaciones pueden no incluir todas o alguna de estas funcionalidades, pero las que sí las incluyen pueden clasificarse mejor que otras en esta página.

- Las aplicaciones de cifrado del sistema operativo (FDE) deberían utilizar seguridad hardware como un TPM o Secure Enclave.
- Las aplicaciones de cifrado de archivos deberían tener soporte de plataformas móviles de primera o terceros.
