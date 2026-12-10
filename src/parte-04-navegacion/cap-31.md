---
fuente: "upstream/privacyguides.org/docs/dns.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Resolutores DNS"
icon: material/dns
descripcion: Recomendamos elegir estos proveedores de DNS cifrado para reemplazar la configuración predeterminada de tu ISP.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }

El **DNS** cifrado con servidores de terceros solo debería usarse para eludir el [bloqueo DNS](https://es.wikipedia.org/wiki/Bloqueo_DNS) básico cuando puedas estar seguro de que no habrá consecuencias. El DNS cifrado no te ayudará a ocultar ninguna de tu actividad de navegación.

[Más información sobre DNS :material-arrow-right-drop-circle:](cap-31-anexo.md){ .md-button }

## Proveedores recomendados

Estos son nuestros resolutores DNS públicos favoritos basados en sus características de privacidad y seguridad, y su rendimiento mundial. Algunos de estos servicios ofrecen bloqueo básico a nivel DNS de malware o rastreadores dependiendo del servidor que elijas, pero si quieres poder ver y personalizar lo que está bloqueado, deberías usar un producto de filtrado DNS dedicado en su lugar.

| Proveedor DNS | Protocolos | Registro / Política de privacidad | [ECS](cap-31-anexo.md#que-es-edns-client-subnet-ecs) | Filtrado | Perfil firmado de Apple |
|---|---|---|---|---|---|
| [**AdGuard Public DNS**](https://adguard-dns.io/en/public-dns.html) | Texto plano <br>DoH/3 <br>DoT <br>DoQ <br>DNSCrypt | Anonimizado[^1] | Anonimizado | Basado en la elección del servidor. La lista de filtros usada se puede encontrar aquí. [:octicons-link-external-24:](https://github.com/AdguardTeam/AdGuardSDNSFilter) | Sí [:octicons-link-external-24:](https://adguard-dns.io/en/blog/encrypted-dns-ios-14.html) |
| [**Cloudflare**](https://developers.cloudflare.com/1.1.1.1/setup) | Texto plano <br>DoH/3 <br>DoT | Anonimizado[^2] | No | Basado en la elección del servidor. | No [:octicons-link-external-24:](https://community.cloudflare.com/t/requesting-1-1-1-1-signed-profiles-for-apple/571846) |
| [**Control D Free DNS**](https://controld.com/free-dns) | Texto plano <br>DoH/3 <br>DoT <br>DoQ | No[^3] | No | Basado en la elección del servidor. | Sí <br>[:simple-apple: iOS](https://docs.controld.com/docs/ios-platform) <br>[:material-apple-finder: macOS](https://docs.controld.com/docs/macos-platform#manual-setup-profile) |
| [**Quad9**](https://quad9.net) | Texto plano <br>DoH/3 <br>DoT <br>DoQ <br>DNSCrypt | Anonimizado[^4] | Opcional | Basado en la elección del servidor. El bloqueo de malware está incluido por defecto. | Sí <br>[:simple-apple: iOS](https://docs.quad9.net/Setup_Guides/iOS/iOS_14_and_later_(Encrypted)) <br>[:material-apple-finder: macOS](https://docs.quad9.net/Setup_Guides/MacOS/Big_Sur_and_later_(Encrypted)) |

[^1]:
    AdGuard almacena métricas de rendimiento agregadas de sus servidores DNS, a saber, el número de solicitudes completas a un servidor particular, el número de solicitudes bloqueadas, y la velocidad de procesamiento de solicitudes. También guardan y almacenan la base de datos de dominios solicitados dentro de las últimas 24 horas.
    > Necesitamos esta información para identificar y bloquear nuevos rastreadores y amenazas.
    > También registramos cuántas veces este o aquel rastreador ha sido bloqueado. Necesitamos esta información para eliminar reglas desactualizadas de nuestros filtros.

    AdGuard DNS: [*Política de privacidad*](https://adguard-dns.io/en/privacy.html)
[^2]:
    Cloudflare recopila y almacena solo los datos limitados de consulta DNS que se envían al resolutor 1.1.1.1. El servicio resolutor 1.1.1.1 no registra datos personales, y la mayor parte de los datos limitados de consulta no personalmente identificables se almacenan solo durante 25 horas.

    Resolutor DNS público 1.1.1.1: [*El compromiso de Cloudflare con la privacidad*](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver)
[^3]:
    Control D solo registra datos de cuenta específicos para resolutores Premium con perfiles DNS personalizados. Los resolutores gratuitos no retienen ningún dato.

    Control D: [*Política de privacidad*](https://controld.com/privacy)
[^4]:
    Quad9 recopila algunos datos con fines de monitorización y respuesta a amenazas. Esos datos pueden entonces ser remezclados y compartidos para fines como hacer avanzar su investigación de seguridad. Quad9 no recopila ni registra direcciones IP ni otros datos que consideren personally identificables.

    Quad9: [*Política de datos y privacidad*](https://quad9.net/privacy/policy)

## Filtrado DNS basado en la nube

Estas soluciones de filtrado DNS ofrecen un panel web donde puedes personalizar las listas de bloqueo según tus necesidades exactas. Estos servicios se pueden usar fácilmente a través de múltiples redes.

### Control D

<div class="admonition recommendation" markdown>

![Logo de Control D](assets/images/dns/control-d.svg){ align=right }

**Control D** es un servicio DNS personalizable que te permite bloquear amenazas de seguridad, contenido no deseado y anuncios a nivel DNS.

Además de sus planes de pago, ofrecen una serie de resolutores DNS preconstruidos que puedes usar de forma gratuita.

[:octicons-home-16: Página principal](https://controld.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://controld.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.controld.com/docs/getting-started){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Control-D-Inc/ctrld){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.controld.setuputility)
- [:simple-appstore: App Store](https://apps.apple.com/app/1518799460)
- [:simple-github: GitHub](https://github.com/Control-D-Inc/ctrld/releases)
- [:fontawesome-brands-windows: Windows](https://docs.controld.com/docs/gui-setup-utility)
- [:simple-apple: macOS](https://docs.controld.com/docs/gui-setup-utility)
- [:simple-linux: Linux](https://docs.controld.com/docs/ctrld)

</details>

</div>

### NextDNS

<div class="admonition recommendation" markdown>

![Logo de NextDNS](assets/images/dns/nextdns.svg){ align=right }

**NextDNS** es un servicio DNS personalizable que te permite bloquear amenazas de seguridad, contenido no deseado y anuncios a nivel DNS.

Ofrecen un plan gratuito totalmente funcional para uso limitado.

[:octicons-home-16: Página principal](https://nextdns.io){ .md-button .md-button--primary }
[:octicons-eye-16:](https://nextdns.io/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://help.nextdns.io){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/nextdns/nextdns){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-appstore: App Store](https://apps.apple.com/app/nextdns/id1463342498)
- [:simple-github: GitHub](https://github.com/nextdns/nextdns/releases)
- [:fontawesome-brands-windows: Windows](https://github.com/nextdns/nextdns/wiki/Windows)
- [:simple-apple: macOS](https://apps.apple.com/us/app/nextdns/id1464122853)
- [:simple-linux: Linux](https://github.com/nextdns/nextdns/wiki)

</details>

</div>

Cuando se usa con una cuenta, NextDNS habilitará las funciones de insights y registro por defecto (ya que algunas funciones lo requieren). Puedes elegir el tiempo de retención y la ubicación de almacenamiento de registros para cualquier registro que elijas conservar, o desactivar los registros por completo.

El plan gratuito de NextDNS es totalmente funcional, pero no debería confiarse para aplicaciones de seguridad u otro filtrado crítico, porque después de 300.000 consultas DNS en un mes todo el filtrado, registro y otra funcionalidad basada en cuenta se desactivan. Aun así se puede usar como un proveedor DNS regular después de ese punto, por lo que tus dispositivos seguirán funcionando y harán consultas seguras vía DNS-sobre-HTTPS (DoH), solo sin tus listas de filtros.

NextDNS también ofrece un servicio DoH público en `https://dns.nextdns.io` y DNS-sobre-TLS/QUIC (DoT/DoQ) en `dns.nextdns.io`, que están disponibles por defecto en Firefox y Chromium, y sujetos a su política de privacidad predeterminada de no registro.

## Proxies DNS cifrados

El software de proxy DNS cifrado proporciona un proxy local para que el [resolutor DNS no cifrado](cap-31-anexo.md#dns-no-cifrado) reenvíe a él. Típicamente, se usa en plataformas que no admiten [DNS cifrado](cap-31-anexo.md#que-es-el-dns-cifrado) de forma nativa.

### RethinkDNS

<div class="admonition recommendation" markdown>

![Logo de RethinkDNS](assets/images/android/rethinkdns.svg#only-light){ align=right }
![Logo de RethinkDNS](assets/images/android/rethinkdns-dark.svg#only-dark){ align=right }

**RethinkDNS** es un cliente Android de código abierto que admite [DoH](cap-31-anexo.md#dns-sobre-https-doh), [DoT](cap-31-anexo.md#dns-sobre-tls-dot), [DNSCrypt](cap-31-anexo.md#dnscrypt) y DNS Proxy. También proporciona funcionalidad adicional como almacenar en caché las respuestas DNS, registrar localmente las consultas DNS, y usar la aplicación como cortafuegos.

[:octicons-home-16: Página principal](https://rethinkdns.com){ .md-button .md-button--primary }
[:octicons-eye-16:](https://rethinkdns.com/privacy){ .card-link title="Política de privacidad" }
[:octicons-info-16:](https://docs.rethinkdns.com){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/celzero/rethink-app){ .card-link title="Código fuente" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:simple-googleplay: Google Play](https://play.google.com/store/apps/details?id=com.celzero.bravedns)
- [:simple-github: GitHub](https://github.com/celzero/rethink-app/releases)

</details>

</div>

Aunque RethinkDNS ocupa el espacio de VPN de Android, todavía puedes usar una VPN u Orbot con la aplicación [añadiendo una configuración WireGuard](https://docs.rethinkdns.com/proxy/wireguard) o [configurando manualmente Orbot como un servidor Proxy](https://docs.rethinkdns.com/firewall/orbot), respectivamente.

### DNSCrypt-Proxy

<div class="admonition recommendation" markdown>

![Logo de DNSCrypt-Proxy](assets/images/dns/dnscrypt-proxy.svg){ align=right }

**DNSCrypt-Proxy** es un proxy DNS con soporte para [DNSCrypt](cap-31-anexo.md#dnscrypt), [DoH](cap-31-anexo.md#dns-sobre-https-doh), y [DNS Anonimizado](https://github.com/DNSCrypt/dnscrypt-proxy/wiki/Anonymized-DNS).

[:octicons-repo-16: Repositorio](https://github.com/DNSCrypt/dnscrypt-proxy#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/DNSCrypt/dnscrypt-proxy/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/DNSCrypt/dnscrypt-proxy){ .card-link title="Código fuente" }
[:octicons-heart-16:](https://opencollective.com/dnscrypt/contribute){ .card-link title="Contribuir" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://github.com/DNSCrypt/dnscrypt-proxy/wiki/Installation-Windows)
- [:simple-apple: macOS](https://github.com/DNSCrypt/dnscrypt-proxy/wiki/Installation-macOS)
- [:simple-linux: Linux](https://github.com/DNSCrypt/dnscrypt-proxy/wiki/Installation-linux)

</details>

</div>

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

La función de DNS anonimizado [no](cap-31-anexo.md#deberia-usar-dns-cifrado) anonimiza otro tráfico de red.

</div>

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

Todos los productos DNS...

- Deben admitir [DNSSEC](cap-31-anexo.md#que-es-dnssec).
- Deben admitir [QNAME Minimization](cap-31-anexo.md#que-es-la-minimizacion-qname).
- Deben anonimizar [ECS](cap-31-anexo.md#que-es-edns-client-subnet-ecs) o deshabilitarlo por defecto.

Además, todos los proveedores públicos...

- No deben registrar ningún dato personal en disco.
    - Como se indica en las notas al pie, algunos proveedores recopilan información de consulta para fines como la investigación de seguridad, pero en tales casos, los datos no deben asociarse con ninguna PII como dirección IP, etc.
- Deberían admitir [anycast](https://es.wikipedia.org/wiki/Anycast) o geo-steering.
