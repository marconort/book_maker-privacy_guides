---
fuente: "upstream/privacyguides.org/docs/os/linux-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de Linux"
icon: simple/linux
descripcion: Linux es un sistema operativo de escritorio de código abierto y centrado en la privacidad, pero no todas las distribuciones son iguales.
---

<!--
SPDX-FileCopyrightText: 2021-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

**Linux** es un sistema operativo de escritorio de código abierto y centrado en la privacidad. Ante la telemetría omnipresente y otras tecnologías que invaden la privacidad en los sistemas operativos convencionales, Linux de escritorio se ha mantenido como la opción clara para las personas que buscan control total sobre sus ordenadores desde cero.

Nuestro sitio web generalmente usa el término «Linux» para describir las distribuciones **de escritorio** de Linux. Otros sistemas operativos que también usan el kernel de Linux como ChromeOS, Android y Qubes OS no se discuten en esta página.

[Nuestras recomendaciones de Linux :material-arrow-right-drop-circle:](cap-21-anexo.md){ .md-button }

## Notas de seguridad

Hay algunas preocupaciones de seguridad notables con Linux de las que deberías ser consciente. A pesar de estos inconvenientes, las distribuciones Linux de escritorio siguen siendo excelentes para la mayoría de las personas que quieren:

- Evitar la telemetría que a menudo viene con los sistemas operativos propietarios
- Mantener la [libertad del software](https://gnu.org/philosophy/free-sw.es.html#las-cuatro-libertades)
- Usar sistemas centrados en la privacidad como [Whonix](cap-21-anexo.md#whonix) o [Tails](cap-21-anexo.md#tails)

### Seguridad del código abierto

Es una [idea equivocada común](cap-04.md#el-software-de-codigo-abierto-siempre-es-seguro-o-el-software-propietario-es-mas-seguro) que Linux y otro software de código abierto son inherentemente seguros simplemente porque el código fuente está disponible. Existe la expectativa de que la verificación comunitaria ocurra regularmente, pero este no es siempre [el caso](https://seirdy.one/posts/2022/02/02/floss-security).

En realidad, la seguridad de la distribución depende de una serie de factores, como la actividad del proyecto, la experiencia del desarrollador, el nivel de rigor aplicado a las revisiones de código, y con qué frecuencia se presta atención a partes específicas del código que pueden permanecer intactas durante años.

### Funciones de seguridad que faltan

En este momento, Linux de escritorio [va por detrás de alternativas](https://discussion.fedoraproject.org/t/fedora-strategy-2028-proposal-fedora-linux-is-as-secure-as-macos/46899/9) como macOS o Android cuando se trata de ciertas funciones de seguridad. Esperamos ver mejoras en estas áreas en el futuro.

- El **arranque verificado** en Linux no es tan robusto como alternativas como el [Arranque Seguro](https://support.apple.com/guide/security/secac71d5623/web) de Apple o el [Arranque Verificado](https://source.android.com/security/verifiedboot) de Android. El arranque verificado previene la manipulación persistente por malware y [ataques de la criada malvada](https://es.wikipedia.org/wiki/Ataque_de_la_criada_malvada), pero sigue siendo en gran parte [no disponible incluso en las distribuciones más avanzadas](https://discussion.fedoraproject.org/t/has-silverblue-achieved-verified-boot/27251/3).

- El **aislamiento (sandboxing) robusto** para aplicaciones en Linux está gravemente ausente, incluso con aplicaciones contenedorizadas como Flatpaks o soluciones de aislamiento como Firejail. Flatpak es la utilidad de aislamiento más prometedora para Linux hasta ahora, pero sigue siendo deficiente en muchas áreas y permite [valores predeterminados inseguros](https://flatkill.org/2020) que permiten a la mayoría de las aplicaciones eludir trivialmente su sandbox.

Además, Linux va por detrás en la implementación de [mitigaciones de exploits](https://madaidans-insecurities.github.io/linux.html#exploit-mitigations) que ahora son estándar en otros sistemas operativos, como Arbitrary Code Guard en Windows o Hardened Runtime en macOS. Además, la mayoría de los programas de Linux y el propio Linux están codificados en lenguajes inseguros en memoria. Los errores de corrupción de memoria son responsables de la [mayoría de las vulnerabilidades](https://msrc.microsoft.com/blog/2019/07/a-proactive-approach-to-more-secure-code) corregidas y asignadas a un CVE. Si bien esto también es cierto para Windows y macOS, están avanzando rápidamente en la adopción de lenguajes seguros en memoria como Rust y Swift, respectivamente.

## Elegir tu distribución

No todas las distribuciones Linux son iguales. Nuestra [página de recomendación de Linux](cap-21-anexo.md) no pretende ser una fuente autorizada sobre qué distribución deberías usar, pero nuestras recomendaciones *sí* están alineadas con las siguientes directrices. Estas son algunas cosas que debes tener en cuenta al elegir una distribución:

### Ciclo de lanzamiento

Recomendamos encarecidamente que elijas distribuciones que se mantengan cerca de las versiones estables del software upstream, a menudo denominadas distribuciones de lanzamiento continuo (rolling release). Esto se debe a que las distribuciones de ciclo de lanzamiento congelado a menudo no actualizan las versiones de los paquetes y se quedan atrás en las actualizaciones de seguridad.

Para distribuciones congeladas como [Debian](https://debian.org/security/faq#handling), se espera que los mantenedores de paquetes hagan backport de parches para corregir vulnerabilidades en lugar de actualizar el software a la «siguiente versión» lanzada por el desarrollador upstream. Algunas correcciones de seguridad (particularmente para software menos popular) [no](https://arxiv.org/abs/2105.14565) reciben un [ID de CVE](https://es.wikipedia.org/wiki/Common_Vulnerabilities_and_Exposures) en absoluto y, por tanto, no llegan a la distribución con este modelo de parcheo. Como resultado, las correcciones de seguridad menores a veces se retienen hasta el siguiente lanzamiento importante.

No creemos que retener paquetes y aplicar parches interinos sea una buena idea, ya que diverge de la forma en que el desarrollador podría haber pretendido que funcionara el software. [Richard Brown](https://rootco.de/aboutme) tiene una presentación sobre esto:

- [Los lanzamientos regulares están equivocados, haz roll por tu vida](https://youtu.be/i8c0mg_mS7U) <small>(YouTube)</small>

### Actualizaciones tradicionales frente a atómicas

Tradicionalmente, las distribuciones Linux se actualizan actualizando secuencialmente los paquetes deseados. Las actualizaciones tradicionales como las usadas en Fedora, Arch Linux y las distribuciones basadas en Debian pueden ser menos fiables si ocurre un error durante la actualización.

Las distribuciones que usan actualizaciones atómicas, por otro lado, aplican las actualizaciones por completo o no en absoluto. En una distribución atómica, si ocurre un error durante la actualización (quizás debido a un fallo de energía), nada se cambia en el sistema.

El método de actualización atómica puede lograr fiabilidad con este modelo y se usa para [distribuciones](cap-21-anexo.md#distribuciones-atomicas) como Silverblue y NixOS. [Adam Šamalík](https://www.linkedin.com/in/adamsamalik/) proporciona una presentación sobre cómo funciona `rpm-ostree` con Silverblue:

- [Intentemos Fedora Silverblue — ¡un sistema operativo de escritorio inmutable! - Adam Šamalík](https://youtu.be/-hpV5l-gJnQ) <small>(YouTube)</small>

### Distribuciones «centradas en la seguridad»

A menudo hay cierta confusión entre las distribuciones «centradas en la seguridad» y las distribuciones de «pentesting». Una búsqueda rápida de «la distribución Linux más segura» a menudo dará resultados como Kali Linux, Black Arch o Parrot OS. Estas distribuciones son distribuciones de pruebas de penetración ofensivas que incluyen herramientas para probar otros sistemas. No incluyen ninguna «seguridad extra» o mitigaciones defensivas destinadas al uso regular.

### Distribuciones basadas en Arch

Arch y las distribuciones basadas en Arch no se recomiendan para quienes son nuevos en Linux (independientemente de la distribución), ya que requieren [mantenimiento regular del sistema](https://wiki.archlinux.org/title/System_maintenance). Arch no tiene un mecanismo de actualización de distribución para las elecciones de software subyacentes. Como resultado, tienes que estar al tanto de las tendencias actuales y adoptar tecnologías por tu cuenta a medida que remplacen prácticas más antiguas.

Para un sistema seguro, también se espera que tengas suficientes conocimientos de Linux para configurar adecuadamente la seguridad de tu sistema, como adoptar un sistema de [control de acceso obligatorio](#control-de-acceso-obligatorio), configurar listas negras de [módulos del kernel](https://es.wikipedia.org/wiki/M%C3%B3dulo_cargable_del_n%C3%BAcleo#Seguridad), endurecer parámetros de arranque, manipular parámetros [sysctl](https://es.wikipedia.org/wiki/Sysctl), y saber qué componentes necesitas como [Polkit](https://es.wikipedia.org/wiki/Polkit).

Las derivadas de Arch diseñadas para hacer Arch «más fácil de usar» no se recomiendan, ya que frecuentemente fomentan malas prácticas de seguridad mientras debilitan el sistema base. Estas prácticas incluyen incluir paquetes desactualizados en repositorios downstream que se actualizan con menos frecuencia que los canales oficiales de Arch. Además, estas distribuciones usualmente no educan adecuadamente a los usuarios sobre los riesgos asociados con el Arch User Repository (AUR).

Cualquiera que use el [Arch User Repository (AUR)](https://wiki.archlinux.org/title/Arch_User_Repository) **debe** sentirse cómodo auditando los PKGBUILDs (las recetas que construyen paquetes) que descargan de ese servicio. Los paquetes AUR son contenido producido por la comunidad y no son verificados de ninguna manera, y por tanto son vulnerables a [:material-package-variant-closed-remove: Ataques a la cadena de suministro](cap-03.md#ataques-contra-ciertas-organizaciones){ .pg-viridian }, lo que de hecho ha ocurrido [en el pasado](https://bleepingcomputer.com/news/security/malware-found-in-arch-linux-aur-package-repository) y más recientemente cuando [1500 paquetes](https://discuss.privacyguides.net/t/around-1-500-aur-packages-compromised-with-rootkit-like-malware/38517) fueron comprometidos.

El AUR siempre debe usarse con moderación, y a menudo hay muchos consejos malos en varias páginas que dirigen a la gente a usar ciegamente [ayudantes de AUR](https://wiki.archlinux.org/title/AUR_helpers) sin advertencias suficientes. Advertencias similares aplican al uso de repositorios Personal Package Archives (PPA) de terceros en distribuciones basadas en Debian o Community Projects (COPR) en Fedora.

Si tienes experiencia con Linux y deseas usar una distribución basada en Arch, Arch Linux mainline es la **única** opción recomendada.

### Kernel Linux-libre y distribuciones «Libre»

Recomendamos **no** usar el kernel Linux-libre, ya que [elimina mitigaciones de seguridad](https://phoronix.com/news/GNU-Linux-Libre-5.7-Released) y [suprime advertencias del kernel](https://news.ycombinator.com/item?id=29674846) sobre microcódigo vulnerable.

### Control de acceso obligatorio

El control de acceso obligatorio es un conjunto de controles de seguridad adicionales que ayudan a confinar partes del sistema como aplicaciones y servicios del sistema. Las dos formas comunes de control de acceso obligatorio encontradas en las distribuciones Linux son [SELinux](https://github.com/SELinuxProject) y [AppArmor](https://apparmor.net). Fedora y Tumbleweed usan SELinux por defecto, con Tumbleweed ofreciendo una opción en su instalador para elegir AppArmor en su lugar.

SELinux en [Fedora](https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started) confina contenedores Linux, máquinas virtuales y demonios de servicio por defecto. AppArmor es usado por el demonio snap para el [aislamiento](https://snapcraft.io/docs/security-sandboxing) de snaps que tienen confinamiento [estricto](https://snapcraft.io/docs/snap-confinement) como [Firefox](https://snapcraft.io/firefox). Hay un esfuerzo comunitario para confinar más partes del sistema en Fedora con el grupo de interés especial [ConfinedUsers](https://fedoraproject.org/wiki/SIGs/ConfinedUsers).

## Recomendaciones generales

### Cifrado de unidad

La mayoría de las distribuciones Linux tienen una opción dentro de su instalador para habilitar el cifrado FDE [LUKS](cap-44.md#linux-unified-key-setup). Si esta opción no está habilitada durante la instalación, el enfoque más sencillo es hacer una copia de seguridad de tus datos y reinstalar, ya que el cifrado normalmente se configura después de la [partición del disco](https://es.wikipedia.org/wiki/Partici%C3%B3n_de_disco) pero antes de que se formateen los [sistemas de archivos](https://es.wikipedia.org/wiki/Sistema_de_archivos). Sin embargo, también es posible en algunos casos cifrar una instalación existente sin reinstalar usando `cryptsetup reencrypt`. Este proceso es más complicado y conlleva un riesgo de pérdida de datos, por lo que siempre deberías hacer una copia de seguridad de tus datos primero. También sugerimos borrar de forma segura tu dispositivo de almacenamiento:

- [Borrado seguro de datos :material-arrow-right-drop-circle:](https://www.privacyguides.org/articles/2022/05/25/secure-data-erasure/)

### Swap

Considera usar [ZRAM](https://wiki.archlinux.org/title/Zram#Using_zram-generator) en lugar de un archivo o partición swap tradicional para evitar escribir datos de memoria potencialmente sensibles en el almacenamiento persistente (y mejorar el rendimiento). Las distribuciones basadas en Fedora [usan ZRAM por defecto](https://fedoraproject.org/wiki/Changes/SwapOnZRAM).

Si requieres funcionalidad de suspender-a-disco (hibernación), seguirás necesitando usar un archivo o partición swap tradicional. Asegúrate de que cualquier espacio swap que tengas en un dispositivo de almacenamiento persistente esté [cifrado](https://wiki.archlinux.org/title/Dm-crypt/Swap_encryption) como mínimo para mitigar algunas de estas amenazas.

### Firmware propietario (Actualizaciones de microcódigo)

Algunas distribuciones Linux (como las basadas en [Linux-libre](https://es.wikipedia.org/wiki/Linux-libre) o las distribuciones DIY) no vienen con las actualizaciones de [microcódigo](https://es.wikipedia.org/wiki/Microc%C3%B3digo) patentado que parchean vulnerabilidades de seguridad críticas. Algunos ejemplos notables de estas vulnerabilidades incluyen [Spectre](https://es.wikipedia.org/wiki/Spectre_(vulnerabilidad_de_seguridad)), [Meltdown](https://es.wikipedia.org/wiki/Meltdown_(vulnerabilidad_de_seguridad)), [SSB](https://es.wikipedia.org/wiki/Speculative_Store_Bypass), [Foreshadow](https://es.wikipedia.org/wiki/Foreshadow), [MDS](https://es.wikipedia.org/wiki/Muestreo_de_datos_microarquitectónico), [SWAPGS](https://es.wikipedia.org/wiki/SWAPGS_(vulnerabilidad_de_seguridad)) y otras [vulnerabilidades de hardware](https://kernel.org/doc/html/latest/admin-guide/hw-vuln/index.html).

**Recomendamos encarecidamente** que instales las actualizaciones de microcódigo, ya que contienen parches de seguridad importantes para la CPU que no se pueden mitigar completamente solo en software. Fedora y openSUSE aplican actualizaciones de microcódigo por defecto.

### Actualizaciones

La mayoría de las distribuciones Linux instalarán automáticamente las actualizaciones o te recordarán que lo hagas. Es importante mantener tu sistema operativo actualizado para que tu software se parchee cuando si se encuentra una vulnerabilidad.

Algunas distribuciones (particularmente aquellas dirigidas a usuarios avanzados) son más básicas y esperan que hagas las cosas tú mismo (por ejemplo, Arch o Debian). Estas requerirán ejecutar el «gestor de paquetes» (`apt`, `pacman`, `dnf`, etc.) manualmente para recibir actualizaciones de seguridad importantes.

Además, algunas distribuciones no descargarán actualizaciones de firmware automáticamente. Para eso, necesitarás instalar [`fwupd`](https://wiki.archlinux.org/title/Fwupd).

### Controles de permisos

Los entornos de escritorio que admiten el protocolo de visualización [Wayland](https://wayland.freedesktop.org) son [más seguros](https://lwn.net/Articles/589147) que aquellos que solo admiten X11. Además, *generalmente* recomendamos instalar y usar aplicaciones que estén aisladas (sandboxed) como las obtenidas vía **Flatpak**. Flatpak admite el protocolo [`security-context-v1`](https://github.com/flatpak/flatpak/pull/4920) y la capacidad de filtrar protocolos D-Bus, que permiten a Flatpak identificar adecuadamente las aplicaciones con el propósito de aislarlas a través de controles de permisos.[^1] Por el contrario, las aplicaciones fuera de los sandboxes son libres de realizar acciones privilegiadas como capturar tu pantalla, ya sea [sobrescribiendo el almacén de permisos del portal](https://invent.kde.org/plasma/xdg-desktop-portal-kde/-/issues/7#note_1112260), o [haciendo uso de protocolos Wayland privilegiados](https://github.com/swaywm/sway/pull/7648#issuecomment-2507730794).

[^1]: Esto expone una forma fiable para que los compositores de Wayland obtengan información identificativa sobre un cliente. Los compositores pueden entonces aplicar políticas de seguridad si se desea. [https://github.com/flatpak/flatpak/commit/f0e626a4b60439f211f06d35df74b675a9ef42f4](https://github.com/flatpak/flatpak/commit/f0e626a4b60439f211f06d35df74b675a9ef42f4)

## Ajustes de privacidad

### Aleatorización de la dirección MAC

Muchas distribuciones Linux de escritorio (Fedora, openSUSE, etc.) vienen con [NetworkManager](https://es.wikipedia.org/wiki/NetworkManager) para configurar los ajustes de Ethernet y Wi-Fi.

Es posible aleatorizar la [dirección MAC](https://es.wikipedia.org/wiki/Direcci%C3%B3n_MAC) al usar NetworkManager. Esto proporciona un poco más de privacidad en redes Wi-Fi ya que dificulta rastrear dispositivos específicos en la red a la que estás conectado. **No** te hace anónimo.

En el terminal, crea un nuevo archivo `/etc/NetworkManager/conf.d/00-macrandomize.conf` y añade lo siguiente:

```text
[device]
wifi.scan-rand-mac-address=yes

[connection]
wifi.cloned-mac-address=random
ethernet.cloned-mac-address=random
```

Luego, reinicia NetworkManager:

```sh
systemctl restart NetworkManager
```

Opcionalmente, cambiar el parámetro de conexión de `random` a `stable` te dará una dirección MAC aleatoria *por red*, pero la mantendrá estable para esa red cuando te vuelvas a conectar a ella más tarde. Usar `random` te dará una dirección MAC aleatoria *por conexión*. Esto puede ser deseable para redes con portales cautivos o donde tienes una asignación DHCP estática, a costa de hacerte más identificable por un único operador de red al que te conectas múltiples veces.

Si estás usando [systemd-networkd](https://es.wikipedia.org/wiki/Systemd#Componentes_auxiliares), establece [`MACAddressPolicy=random`](https://freedesktop.org/software/systemd/man/systemd.link.html#MACAddressPolicy=) en tu configuración .link para aleatorizar tu dirección MAC. Para habilitar [RFC 7844 (Perfiles de anonimato para clientes DHCP)](https://freedesktop.org/software/systemd/man/systemd.network.html#Anonymize=), también debes establecer Anonymize=yes en la sección [DHCPv4] de tu configuración .network.

La aleatorización de la dirección MAC es principalmente beneficiosa para las conexiones Wi-Fi. Para las conexiones Ethernet, aleatorizar tu dirección MAC proporciona poco (si algún) beneficio, porque un administrador de red puede identificar trivialmente tu dispositivo por otros medios (como inspeccionar el puerto al que estás conectado en el switch de red). La aleatorización de direcciones MAC Wi-Fi depende del soporte del firmware del controlador de la interfaz de red inalámbrica.

### Otros identificadores

Hay otros identificadores del sistema de los que puede que desees tener cuidado. Deberías darle alguna consideración para ver si aplica a tu [modelo de amenazas](cap-02.md):

- **Nombres de host:** El nombre de host de tu sistema se comparte con las redes a las que te conectas. Deberías evitar incluir términos identificativos como tu nombre o sistema operativo en tu nombre de host, quedándote en su lugar con términos genéricos o cadenas aleatorias.
- **Nombres de usuario:** Del mismo modo, tu nombre de usuario se usa de diversas formas en todo tu sistema. Considera usar términos genéricos como «user» en lugar de tu nombre real.

### Conteo de sistemas

El Proyecto Fedora [cuenta](https://fedoraproject.org/wiki/Changes/DNF_Better_Counting) cuántos sistemas únicos acceden a sus mirrors usando una variable [`countme`](https://fedoraproject.org/wiki/Changes/DNF_Better_Counting#Detailed_Description) en lugar de un ID único. Fedora hace esto para determinar la carga y aprovisionar mejores servidores para las actualizaciones donde sea necesario.

Esta [opción](https://dnf.readthedocs.io/en/latest/conf_ref.html#options-for-both-main-and-repo) está actualmente desactivada por defecto. Recomendamos añadir `countme=false` a `/etc/dnf/dnf.conf` por si acaso se habilita en el futuro. En sistemas que usan `rpm-ostree` como Silverblue, la opción `countme` está deshabilitada enmascarando el temporizador [rpm-ostree-countme](https://fedoramagazine.org/getting-better-at-counting-rpm-ostree-based-systems).

openSUSE también usa un [ID único](https://en.opensuse.org/openSUSE:Statistics) para contar sistemas, que se puede desactivar vaciando el archivo `/var/lib/zypp/AnonymousUniqueId`.
