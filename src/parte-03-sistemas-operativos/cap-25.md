---
fuente: "upstream/privacyguides.org/docs/os/qubes-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de Qubes"
icon: simple/qubesos
descripcion: Qubes es un sistema operativo construido en torno al aislamiento de aplicaciones dentro de *qubes* (anteriormente «VM») para una seguridad reforzada.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

[**Qubes OS**](cap-21-anexo.md#qubes-os) es un sistema operativo de código abierto que usa el hipervisor [Xen](https://es.wikipedia.org/wiki/Xen) para proporcionar una seguridad robusta para la computación de escritorio a través de *qubes* aislados (que son Máquinas Virtuales). Puedes asignar a cada *qube* un nivel de confianza basado en su propósito. Qubes OS proporciona seguridad mediante el aislamiento. Solo permite acciones caso por caso y, por tanto, es lo opuesto a la [enumeración de maldad](https://ranum.com/security/computer_security/editorials/dumb).

## ¿Cómo funciona Qubes OS?

Qubes usa [compartimentación](https://qubes-os.org/intro) para mantener el sistema seguro. Los qubes se crean a partir de plantillas, siendo las predeterminadas para Fedora, Debian y [Whonix](cap-21-anexo.md#whonix). Qubes OS también te permite crear *qubes* desechables de un solo uso ([disposables](https://qubes-os.org/doc/how-to-use-disposables)).

<details class="note" markdown>
<summary>El término <em>qubes</em> se está actualizando gradualmente para evitar referirse a ellos como «máquinas virtuales».</summary>

Parte de la información aquí y en la documentación de Qubes OS puede contener lenguaje contradictorio ya que el término "appVM" se está cambiando gradualmente a "qube". Los qubes no son máquinas virtuales completas, pero mantienen funcionalidades similares a las VM.

</details>

![Arquitectura de Qubes](../assets/images-localized/qubes/qubes-trust-level-architecture.png)
<figcaption>Arquitectura de Qubes, Crédito: What is Qubes OS Intro</figcaption>

Cada qube tiene un [borde de color](https://qubes-os.org/screenshots) que puede ayudarte a hacer un seguimiento del dominio en el que se ejecuta. Podrías, por ejemplo, usar un color específico para tu navegador bancario, mientras usas un color diferente para un navegador general no confiable.

![Borde de color](../assets/images-localized/qubes/r4.0-xfce-three-domains-at-work.png)
<figcaption>Bordes de ventana de Qubes, Crédito: Qubes Screenshots</figcaption>

## ¿Por qué debería usar Qubes?

Qubes OS es útil si tu [modelo de amenazas](cap-02.md) requiere una seguridad y aislamiento robustos, como si crees que vas a abrir archivos no confiables de fuentes no confiables. Una razón típica para usar Qubes OS es abrir documentos de fuentes desconocidas, pero la idea es que si un solo qube se ve comprometido, no afectará al resto del sistema.

Qubes OS utiliza el Xen VM [dom0](https://wiki.xenproject.org/wiki/Dom0) para controlar otros *qubes* en el sistema operativo anfitrión, todos los cuales muestran ventanas de aplicaciones individuales dentro del entorno de escritorio de dom0. Hay muchos usos para este tipo de arquitectura. Aquí hay algunas tareas que puedes realizar. Puedes ver cuán mucho más seguras se hacen estos procesos al incorporar múltiples pasos.

### Copiar y pegar texto

Puedes [copiar y pegar texto](https://qubes-os.org/doc/how-to-copy-and-paste-text) usando `qvm-copy-to-vm` o las siguientes instrucciones:

1. Pulsa **Ctrl+C** para decirle al *qube* en el que estás que quieres copiar algo.
2. Pulsa **Ctrl+Shift+C** para decirle al *qube* que haga este búfer disponible para el portapapeles global.
3. Pulsa **Ctrl+Shift+V** en el *qube* de destino para hacer que el portapapeles global esté disponible.
4. Pulsa **Ctrl+V** en el *qube* de destino para pegar el contenido del búfer.

### Intercambio de archivos

Para copiar y pegar archivos y directorios (carpetas) de un *qube* a otro, puedes usar la opción **Copiar a otra AppVM...** o **Mover a otra AppVM...**. La diferencia es que la opción **Mover** eliminará el archivo original. Cualquiera de las dos opciones protegerá tu portapapeles de ser filtrado a cualquier otro *qube*. Esto es más seguro que la transferencia de archivos air-gapped. Un ordenador air-gapped seguirá viéndose obligado a analizar particiones o sistemas de archivos. Eso no se requiere con el sistema de copia inter-qube.

<details class="note" markdown>
<summary>Los qubes no tienen sus propios sistemas de archivos.</summary>

Puedes [copiar y mover archivos](https://qubes-os.org/doc/how-to-copy-and-move-files) entre *qubes*. Al hacerlo, los cambios no se realizan inmediatamente y se pueden deshacer fácilmente en caso de accidente. Cuando ejecutas un *qube*, no tiene un sistema de archivos persistente. Puedes crear y eliminar archivos, pero estos cambios son efímeros.

</details>

### Interacciones inter-VM

El framework [qrexec](https://qubes-os.org/doc/qrexec) es una parte central de Qubes que permite la comunicación entre dominios. Está construido sobre la biblioteca Xen *vchan*, que facilita el [aislamiento mediante políticas](https://qubes-os.org/news/2020/06/22/new-qrexec-policy-system).

## Conectarse a Tor vía una VPN

[Recomendamos](cap-26-anexo.md) conectarse a la red Tor vía un proveedor de [VPN](cap-17-anexo.md), y afortunadamente Qubes hace esto fácil de hacer con una combinación de ProxyVMs y Whonix.

Después de [crear una nueva ProxyVM](https://forum.qubes-os.org/t/configuring-a-proxyvm-vpn-gateway/19061) que se conecta a la VPN de tu elección, puedes encadenar tus qubes de Whonix a esa ProxyVM **antes** de que se conecten a la red Tor, estableciendo el NetVM de tu **Gateway** de Whonix (`sys-whonix`) a la ProxyVM recién creada.

Tus qubes deberían estar configurados de manera similar a esta:

| Nombre del qube | Descripción del qube | NetVM |
|-----------------|----------------------|-------|
| sys-net | *Tu qube de red predeterminado (preinstalado)* | *n/a* |
| sys-firewall | *Tu qube de cortafuegos predeterminado (preinstalado)* | sys-net |
| ==sys-proxyvm== | La ProxyVM de VPN que [creaste](https://forum.qubes-os.org/t/configuring-a-proxyvm-vpn-gateway/19061) | sys-firewall |
| sys-whonix | Tu VM Gateway de Whonix | ==sys-proxyvm== |
| anon-whonix | Tu VM Workstation de Whonix | sys-whonix |

## Recursos adicionales

Para información adicional te animamos a consultar las extensas páginas de documentación de Qubes OS ubicadas en el [Sitio web de Qubes OS](https://qubes-os.org/doc). Copias sin conexión se pueden descargar del [repositorio de documentación](https://github.com/QubesOS/qubes-doc) de Qubes OS.

- [Posiblemente el sistema operativo más seguro del mundo](https://opentech.fund/news/qubes-os-arguably-the-worlds-most-secure-operating-system-motherboard) (Open Technology Fund)
- [Compartimentación de software frente a separación física](https://invisiblethingslab.com/resources/2014/Software_compartmentalization_vs_physical_separation.pdf) (J. Rutkowska)
- [Particionar mi vida digital en dominios de seguridad](https://blog.invisiblethings.org/2011/03/13/partitioning-my-digital-life-into.html) (J. Rutkowska)
- [Artículos relacionados](https://qubes-os.org/news/categories/#articles) (Qubes OS)
