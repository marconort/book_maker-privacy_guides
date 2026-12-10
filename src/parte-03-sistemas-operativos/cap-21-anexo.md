---
fuente: "upstream/privacyguides.org/docs/desktop.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Escritorio/PC"
icon: simple/linux
descripcion: Las distribuciones Linux se recomiendan comúnmente para la protección de la privacidad y la libertad del software.
---

<!--
SPDX-FileCopyrightText: 2019-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2015-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

Las distribuciones Linux se recomiendan comúnmente para la protección de la privacidad y la libertad del software. Si aún no usas Linux, a continuación hay algunas distribuciones que sugerimos probar, así como algunos consejos generales de mejora de la privacidad y la seguridad que son aplicables a muchas distribuciones Linux. Ten en cuenta que algunos de nuestros logiciels recomendados pueden no estar empaquetados para tu distribución Linux elegida.

- [Visión general de Linux :material-arrow-right-drop-circle:](cap-21.md)

## Distribuciones tradicionales

### Fedora Linux

<div class="admonition recommendation" markdown>

![Logo de Fedora](assets/images/linux-desktop/fedora.svg){ align=right }

**Fedora Linux** es nuestra distribución de escritorio recomendada para personas nuevas en Linux. Fedora generalmente adopta tecnologías más nuevas (por ejemplo, [Wayland](https://wayland.freedesktop.org) y [PipeWire](https://pipewire.org)) antes que otras distribuciones. Estas nuevas tecnologías a menudo vienen con mejoras en seguridad, privacidad y usabilidad en general.

[:octicons-home-16: Página principal](https://fedoraproject.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.fedoraproject.org/en-US/docs){ .card-link title="Documentación" }
[:octicons-heart-16:](https://whatcanidoforfedora.org){ .card-link title="Contribuir" }

</details>

</div>

Fedora viene en dos ediciones principales de escritorio, [Fedora Workstation](https://fedoraproject.org/workstation), que usa el entorno de escritorio GNOME, y [Fedora KDE Plasma Desktop](https://fedoraproject.org/kde), que usa KDE. Históricamente, Fedora Workstation ha sido más popular y ampliamente recomendada, pero KDE ha estado ganando popularidad y proporciona una experiencia más similar a Windows, lo que puede hacer que la transición a Linux sea más fácil para algunos. Los beneficios de seguridad y privacidad de ambas ediciones son muy similares, por lo que en su mayoría se reduce a preferencia personal.

Fedora tiene un ciclo de lanzamiento semi-continuo. Mientras que algunos paquetes como el entorno de escritorio se congelan hasta el siguiente lanzamiento de Fedora, la mayoría de los paquetes (incluido el kernel) se actualizan frecuentemente durante toda la vida útil del lanzamiento. Cada lanzamiento de Fedora tiene soporte durante un año, con una nueva versión lanzada cada 6 meses.

### openSUSE Tumbleweed

<div class="admonition recommendation" markdown>

![Logo de openSUSE Tumbleweed](assets/images/linux-desktop/opensuse-tumbleweed.svg){ align=right }

**openSUSE Tumbleweed** es una distribución estable de lanzamiento continuo (rolling release).

openSUSE Tumbleweed usa [Btrfs](https://es.wikipedia.org/wiki/Btrfs) y [Snapper](https://en.opensuse.org/openSUSE:Snapper_Tutorial) para garantizar que las instantáneas se puedan revertir en caso de que haya un problema.

[:octicons-home-16: Página principal](https://get.opensuse.org/tumbleweed){ .md-button .md-button--primary }
[:octicons-info-16:](https://doc.opensuse.org){ .card-link title="Documentación" }
[:octicons-heart-16:](https://shop.opensuse.org){ .card-link title="Contribuir" }

</details>

</div>

Al igual que la recomendación de evitar X11 en nuestros [criterios](#criterios) para distribuciones Linux, recomendamos evitar los entornos de escritorio que solo admiten el sistema de ventanas X11 heredado (por ejemplo, Xfce). Actualmente, KDE Plasma usa X11 por defecto, pero Wayland es compatible.

Tumbleweed sigue un modelo de lanzamiento continuo donde cada actualización se libera como una instantánea de la distribución. Cuando actualizas tu sistema, se descarga una nueva instantánea. Cada instantánea se ejecuta a través de una serie de pruebas automatizadas por [openQA](https://openqa.opensuse.org) para garantizar su calidad.

### Arch Linux

<div class="admonition recommendation" markdown>

![Logo de Arch](assets/images/linux-desktop/archlinux.svg){ align=right }

**Arch Linux** es una distribución ligera, de hazlo tú mismo (DIY), lo que significa que solo obtienes lo que instalas. Para más información consulta su [FAQ](https://wiki.archlinux.org/title/Frequently_asked_questions).

[:octicons-home-16: Página principal](https://archlinux.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://wiki.archlinux.org){ .card-link title="Documentación" }
[:octicons-heart-16:](https://archlinux.org/donate){ .card-link title="Contribuir" }

</details>

</div>

Arch Linux tiene un ciclo de lanzamiento continuo. No hay un calendario de lanzamientos fijo y los paquetes se actualizan muy frecuentemente.

Al ser una distribución DIY, se [espera que configures y mantengas](cap-21.md#distribuciones-basadas-en-arch) tu sistema por tu cuenta. Arch tiene un [instalador oficial](https://wiki.archlinux.org/title/Archinstall) para hacer el proceso de instalación un poco más fácil.

Una gran parte de [los paquetes de Arch Linux](https://reproducible.archlinux.org) son [reproducibles](https://reproducible-builds.org)[^1].

## Distribuciones atómicas

Las **distribuciones atómicas** (a veces también denominadas **distribuciones inmutables**) son sistemas operativos que gestionan la instalación y actualización de paquetes superponiendo cambios sobre tu imagen de sistema central, en lugar de modificar directamente el sistema. Las ventajas de las distribuciones atómicas incluyen una mayor estabilidad y la capacidad de revertir fácilmente las actualizaciones. Consulta [*Tradicional frente a actualizaciones atómicas*](cap-21.md#tradicionales-frente-a-actualizaciones-atomicas) para más información.

### Fedora Atomic Desktops

<div class="admonition recommendation" markdown>

![Logo de Fedora](assets/images/linux-desktop/fedora.svg){ align=right }

**Fedora Atomic Desktops** son variantes de Fedora que usan el gestor de paquetes `rpm-ostree` y tienen un fuerte enfoque en flujos de trabajo contenedorizados y Flatpak para aplicaciones de escritorio. Todas estas variantes siguen el mismo calendario de lanzamientos que Fedora Workstation, beneficiándose de las mismas actualizaciones rápidas y manteniéndose muy cerca del upstream.

[:octicons-home-16: Página principal](https://fedoraproject.org/atomic-desktops){ .md-button .md-button--primary }
[:octicons-info-16:](https://docs.fedoraproject.org/en-US/emerging){ .card-link title="Documentación" }
[:octicons-heart-16:](https://whatcanidoforfedora.org){ .card-link title="Contribuir" }

</details>

</div>

[Fedora Atomic Desktops](https://fedoramagazine.org/introducing-fedora-atomic-desktops) vienen en una variedad de sabores dependiendo del entorno de escritorio que prefieras. Al igual que la recomendación de evitar X11 en nuestros [criterios](#criterios) para distribuciones Linux, recomendamos evitar los sabores que solo admiten el sistema de ventanas X11 heredado.

Estos sistemas operativos difieren de Fedora Workstation en que reemplazan el gestor de paquetes [DNF](https://docs.fedoraproject.org/en-US/quick-docs/dnf) con una alternativa mucho más avanzada llamada [`rpm-ostree`](https://coreos.github.io/rpm-ostree). El gestor de paquetes `rpm-ostree` funciona descargando una imagen base para el sistema, y luego superponiendo paquetes sobre ella en un árbol de commits [git](https://es.wikipedia.org/wiki/Git)-like. Cuando el sistema se actualiza, se descarga una nueva imagen base y los overlays se aplicarán a esa nueva imagen.

Después de que la actualización se complete, reiniciarás el sistema en el nuevo despliegue. `rpm-ostree` mantiene dos despliegues del sistema para que puedas revertir fácilmente si algo se rompe en el nuevo despliegue. También existe la opción de fijar más despliegues según sea necesario.

[Flatpak](https://flatpak.org) es el método principal de instalación de paquetes en estas distribuciones, ya que `rpm-ostree` solo está destinado a superponer paquetes que no pueden permanecer dentro de un contenedor sobre la imagen base.

Como alternativa a los Flatpaks, existe la opción de [Toolbx](https://docs.fedoraproject.org/en-US/fedora-silverblue/toolbox) para crear contenedores [Podman](https://podman.io) que imitan un entorno tradicional de Fedora, una [función útil](https://containertoolbx.org) para el desarrollador exigente. Estos contenedores comparten un directorio home con el sistema operativo anfitrión.

### NixOS

<div class="admonition recommendation" markdown>

![Logo de NixOS](assets/images/linux-desktop/nixos.svg){ align=right }

NixOS es una distribución independiente basada en el gestor de paquetes Nix con un enfoque en la reproducibilidad y fiabilidad.

[:octicons-home-16: Página principal](https://nixos.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://nixos.org/learn.html){ .card-link title="Documentación" }
[:octicons-heart-16:](https://nixos.org/donate.html){ .card-link title="Contribuir" }

</details>

</div>

El gestor de paquetes de NixOS mantiene cada versión de cada paquete en una carpeta diferente en el **Nix store**. Debido a esto, puedes tener diferentes versiones del mismo paquete instaladas en tu sistema. Después de que el contenido del paquete se ha escrito en la carpeta, la carpeta se hace de solo lectura.

NixOS también proporciona actualizaciones atómicas. Primero descarga (o compila) los paquetes y archivos para la nueva generación del sistema y luego cambia a ella. Hay diferentes formas de cambiar a una nueva generación: puedes decirle a NixOS que la active después de reiniciar, o puedes cambiar a ella en tiempo de ejecución. También puedes *probar* la nueva generación cambiando a ella en tiempo de ejecución, pero no estableciéndola como la generación actual del sistema. Si algo se rompe durante el proceso de actualización, puedes simplemente reiniciar para volver a una versión funcional de tu sistema.

El gestor de paquetes Nix usa un lenguaje puramente funcional —que también se llama Nix— para definir paquetes.

[Nixpkgs](https://github.com/nixos/nixpkgs) (la principal fuente de paquetes) está contenido en un único repositorio de GitHub. También puedes definir tus propios paquetes en el mismo lenguaje y luego incluirlos fácilmente en tu configuración.

Nix es un gestor de paquetes basado en fuentes; si no hay una precompilada disponible en la caché binaria, Nix simplemente compilará el paquete desde la fuente usando su definición. Compila cada paquete en un entorno *puro* aislado (sandboxed), que es lo más independiente posible del sistema anfitrión. Los binarios compilados con este método son reproducibles[^1].

## Distribuciones enfocadas en la seguridad

### Qubes OS

<div class="admonition recommendation" markdown>

![Logo de Qubes OS](assets/images/qubes/qubes_os.svg){ align=right }

**Qubes OS** es una distribución de seguridad que aísla aplicaciones en *qubes* (VMs) para una seguridad reforzada. Consulta nuestra [visión general de Qubes](cap-25.md) para más información.

[:octicons-home-16: Página principal](https://qubes-os.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://doc.qubes-os.org){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/QubesOS){ .card-link title="Código fuente" }

</details>

</div>

### Kicksecure

<div class="admonition recommendation" markdown>

![Logo de Kicksecure](assets/images/linux-desktop/kicksecure.svg){ align=right }

**Kicksecure** es un fork de seguridad de Whonix basado en Debian, centrado en proporcionar un escritorio seguro y anónimo.

[:octicons-home-16: Página principal](https://kicksecure.com){ .md-button .md-button--primary }
[:octicons-info-16:](https://www.kicksecure.com/wiki/Documentation){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Kicksecure/security-misc){ .card-link title="Código fuente" }

</details>

</div>

### Whonix

<div class="admonition recommendation" markdown>

![Logo de Whonix](assets/images/linux-desktop/whonix.svg){ align=right }

**Whonix** es un sistema operativo basado en Kicksecure diseñado para ejecutarse como una máquina virtual dentro de [Qubes OS](cap-25.md). Está diseñado para proporcionar anonimato usando Tor.

[:octicons-home-16: Página principal](https://whonix.org){ .md-button .md-button--primary }
[:octicons-info-16:](https://www.whonix.org/wiki/Documentation){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Whonix){ .card-link title="Código fuente" }

</details>

</div>

### Tails

<div class="admonition recommendation" markdown>

![Logo de Tails](assets/images/linux-desktop/tails.svg){ align=right }

**Tails** es una distribución Linux independiente y portátil basada en Debian que enruta todo el tráfico a través de Tor. Se puede usar sin dejar rastro en el ordenador que estás usando.

[:octicons-home-16: Página principal](https://tails.net){ .md-button .md-button--primary }
[:octicons-info-16:](https://tails.net/doc){ .card-link title="Documentación" }
[:octicons-code-16:](https://gitlab.tails.boum.org/tails/tails){ .card-link title="Código fuente" }

</details>

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

### Distribuciones tradicionales

- Debe ser software de código abierto.
- Debe proporcionar actualizaciones oportunas.
- Debe usar Wayland como protocolo de visualización predeterminado.
- Debe admitir actualizaciones atómicas o inmutables, como las imágenes inmutables (immutable) o un diseño de sistema de solo lectura con una capa de escritura superpuesta.
- Debe admitir el cifrado de disco completo (FDE) con LUKS.
- No debe congelar las actualizaciones. Las distribuciones de lanzamiento fijo (por ejemplo, Debian) no son recomendadas.

### Distribuciones atómicas

- Debe usar un sistema de archivos raíz de solo lectura (por ejemplo, con `rpm-ostree` o `git`-like commit tree).
- Debe admitir actualizaciones atómicas mediante imágenes de sistema pre-construidas.
- Debe admitir la reversión a imágenes anteriores.
- Debe admitir el cifrado de disco completo (FDE) con LUKS.

[^1]: Ver [reproducible-builds.org](https://reproducible-builds.org) para más información.
