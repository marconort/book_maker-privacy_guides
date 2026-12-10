---
fuente: "upstream/privacyguides.org/docs/advanced/dns-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Visión general de DNS"
icon: material/dns
descripcion: El Sistema de Nombres de Dominio es la «guía telefónica de internet», ayudando a tu navegador a encontrar el sitio web que busca.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon and Daniel Gray
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

El [Sistema de Nombres de Dominio](https://es.wikipedia.org/wiki/Sistema_de_nombres_de_dominio) (DNS) es la «guía telefónica de internet». DNS traduce nombres de dominio a direcciones IP para que los navegadores y otros servicios puedan cargar recursos de internet, a través de una red descentralizada de servidores.

## ¿Qué es DNS?

Cuando visitas un sitio web, se devuelve una dirección numérica. Por ejemplo, cuando visitas `privacyguides.org`, la dirección `192.98.54.105` es devuelta.

DNS ha existido desde los [primeros días](https://es.wikipedia.org/wiki/Sistema_de_nombres_de_dominio#Historia) de internet. Las solicitudes DNS hechas hacia y desde servidores DNS **generalmente no** están cifradas. En un entorno residencial, a un cliente se le dan servidores por el ISP vía [DHCP](https://es.wikipedia.org/wiki/Protocolo_de_configuraci%C3%B3n_din%C3%A1mica_de_host).

Las solicitudes DNS no cifradas pueden ser fácilmente **vigiladas** y **modificadas** en tránsito. En algunas partes del mundo, se ordena a los ISP hacer [filtrado DNS](https://es.wikipedia.org/wiki/Bloqueo_DNS) primitivo. Cuando solicitas la dirección IP de un dominio que está bloqueado, el servidor puede no responder o puede responder con una dirección IP diferente. Como el protocolo DNS no está cifrado, el ISP (o cualquier operador de red) puede usar [DPI](https://es.wikipedia.org/wiki/Inspecci%C3%B3n_profunda_de_paquetes) para monitorizar las solicitudes. Los ISP también pueden bloquear solicitudes basándose en características comunes, independientemente de qué servidor DNS se use.

A continuación, discutimos y proporcionamos un tutorial para probar lo que un observador externo puede ver usando DNS regular no cifrado y [DNS cifrado](#que-es-el-dns-cifrado).

### DNS no cifrado

1. Usando [`tshark`](https://wireshark.org/docs/man-pages/tshark.html) (parte del proyecto [Wireshark](https://es.wikipedia.org/wiki/Wireshark)) podemos monitorizar y registrar el flujo de paquetes de internet. Este comando registra paquetes que cumplen las reglas especificadas:

    ```bash
    tshark -w /tmp/dns.pcap udp port 53 and host 1.1.1.1 or host 8.8.8.8
    ```

2. Podemos entonces usar [`dig`](https://es.wikipedia.org/wiki/Dig_(comando)) (Linux, macOS, etc.) o [`nslookup`](https://es.wikipedia.org/wiki/Nslookup) (Windows) para enviar la consulta DNS a ambos servidores. Software como los navegadores web hacen estas búsquedas automáticamente, a menos que estén configurados para usar DNS cifrado.

   === "Linux, macOS"

        ```
        dig +noall +answer privacyguides.org @1.1.1.1
        dig +noall +answer privacyguides.org @8.8.8.8
        ```
   === "Windows"

        ```
        nslookup privacyguides.org 1.1.1.1
        nslookup privacyguides.org 8.8.8.8
        ```

3. A continuación, queremos [analizar](https://wireshark.org/docs/wsug_html_chunked/ChapterIntroduction.html#ChIntroWhatIs) los resultados:

   === "Wireshark"

        ```
        wireshark -r /tmp/dns.pcap
        ```

   === "tshark"

        ```
        tshark -r /tmp/dns.pcap
        ```

Si ejecutas el comando de Wireshark anterior, el panel superior muestra los "[frames](https://es.wikipedia.org/wiki/Trama_Ethernet)", y el panel inferior muestra todos los datos sobre el frame seleccionado. Las soluciones empresariales de filtrado y monitorización (como las adquiridas por gobiernos) pueden hacer el proceso automáticamente, sin interacción humana, y pueden agregar esos frames para producir datos estadísticos útiles para el observador de red.

| N.º | Tiempo   | Origen    | Destino   | Protocolo | Longitud | Info                                                                   |
|-----|----------|-----------|-----------|-----------|----------|------------------------------------------------------------------------|
| 1   | 0.000000 | 192.0.2.1 | 1.1.1.1   | DNS       | 104      | Consulta estándar 0x58ba A privacyguides.org OPT                          |
| 2   | 0.293395 | 1.1.1.1   | 192.0.2.1 | DNS       | 108      | Respuesta a consulta estándar 0x58ba A privacyguides.org A 198.98.54.105 OPT |
| 3   | 1.682109 | 192.0.2.1 | 8.8.8.8   | DNS       | 104      | Consulta estándar 0xf1a9 A privacyguides.org OPT                          |
| 4   | 2.154698 | 8.8.8.8   | 192.0.2.1 | DNS       | 108      | Respuesta a consulta estándar 0xf1a9 A privacyguides.org A 198.98.54.105 OPT |

Un observador podría modificar cualquiera de estos paquetes.

## ¿Qué es el «DNS cifrado»?

El DNS cifrado puede referirse a uno de varios protocolos, siendo los más comunes [DNSCrypt](#dnscrypt), [DNS sobre TLS](#dns-sobre-tls-dot) y [DNS sobre HTTPS](#dns-sobre-https-doh).

### DNSCrypt

[**DNSCrypt**](https://es.wikipedia.org/wiki/DNSCrypt) fue uno de los primeros métodos de cifrar consultas DNS. DNSCrypt opera en el puerto 443 y funciona con los protocolos de transporte TCP o UDP. DNSCrypt nunca fue enviado al [Grupo de Trabajo de Ingeniería de Internet (IETF)](https://es.wikipedia.org/wiki/Internet_Engineering_Task_Force) ni ha pasado por el proceso de [Solicitud de Comentarios (RFC)](https://es.wikipedia.org/wiki/Request_for_Comments), por lo que no se ha usado ampliamente fuera de unas pocas [implementaciones](https://dnscrypt.info/implementations). Como resultado, ha sido en gran parte reemplazado por el más popular [DNS sobre HTTPS](#dns-sobre-https-doh).

### DNS sobre TLS (DoT)

[**DNS sobre TLS**](https://es.wikipedia.org/wiki/DNS_sobre_TLS) es otro método para cifrar la comunicación DNS que está definido en [RFC 7858](https://datatracker.ietf.org/doc/html/rfc7858). El soporte se implementó primero en Android 9, iOS 14, y en Linux en [systemd-resolved](https://freedesktop.org/software/systemd/man/resolved.conf.html#DNSOverTLS=) en la versión 237. La preferencia en la industria se ha estado moviendo de DoT a DoH en los últimos años, ya que DoT es un [protocolo complejo](https://dnscrypt.info/faq) y tiene cumplimiento variable con el RFC a través de las implementaciones que existen. DoT también opera en un puerto dedicado 853 que puede ser bloqueado fácilmente por cortafuegos restrictivos.

### DNS sobre HTTPS (DoH)

[**DNS sobre HTTPS**](https://es.wikipedia.org/wiki/DNS_sobre_HTTPS), tal como se define en [RFC 8484](https://datatracker.ietf.org/doc/html/rfc8484), empaqueta las consultas en el protocolo [HTTP/2](https://es.wikipedia.org/wiki/HTTP/2) y proporciona seguridad con HTTPS. El soporte se añadió primero en navegadores web como Firefox 60 y Chrome 83.

La implementación nativa de DoH apareció en iOS 14, macOS 11, Microsoft Windows, y Android 13 (sin embargo, no se habilitará [por defecto](https://android-review.googlesource.com/c/platform/packages/modules/DnsResolver/+/1833144)). El soporte general de escritorio Linux está esperando la [implementación](https://github.com/systemd/systemd/issues/8639) de systemd, por lo que [instalar software de terceros sigue siendo necesario](cap-31.md#proxies-dns-cifrados).

### Soporte nativo del sistema operativo

#### Android

Android 9 y superior admiten DNS sobre TLS. Los ajustes se pueden encontrar en: **Ajustes** &rarr; **Red e internet** &rarr; **DNS privado**.

#### Dispositivos Apple

Las últimas versiones de iOS, iPadOS, tvOS y macOS, admiten tanto DoT como DoH. Ambos protocolos son compatibles de forma nativa vía [perfiles de configuración](https://support.apple.com/guide/security/configuration-profile-enforcement-secf6fb9f053/web) o a través de la [API de Ajustes DNS](https://developer.apple.com/documentation/networkextension/dns_settings).

Después de la instalación de un perfil de configuración o una aplicación que use la API de Ajustes DNS, se puede seleccionar la configuración DNS. Si una VPN está activa, la resolución dentro del túnel VPN usará los ajustes DNS de la VPN y no tus ajustes de todo el sistema.

Apple no proporciona una interfaz nativa para crear perfiles DNS cifrados. [Secure DNS profile creator](https://dns.notjakob.com/tool.html) es una herramienta no oficial para crear tus propios perfiles DNS cifrados; sin embargo, no estarán firmados. Se prefieren los perfiles firmados; la firma valida el origen de un perfil y ayuda a asegurar la integridad de los perfiles. Se da una etiqueta verde "Verificado" a los perfiles de configuración firmados. Para más información sobre la firma de código, consulta [Acerca de la firma de código](https://developer.apple.com/library/archive/documentation/Security/Conceptual/CodeSigningGuide/Introduction/Introduction.html).

#### Linux

`systemd-resolved`, que muchas distribuciones Linux usan para hacer sus búsquedas DNS, aún no [admite DoH](https://github.com/systemd/systemd/issues/8639). Si quieres usar DoH, necesitarás instalar un proxy como [dnscrypt-proxy](cap-31.md#dnscrypt-proxy) y [configurarlo](https://wiki.archlinux.org/title/Dnscrypt-proxy) para tomar todas las consultas DNS de tu resolutor de sistema y reenviarlas sobre HTTPS.

## ¿Qué puede ver una parte externa?

En este ejemplo registraremos lo que ocurre cuando hacemos una solicitud DoH:

1. Primero, inicia `tshark`:

    ```bash
    tshark -w /tmp/dns_doh.pcap -f "tcp port https and host 1.1.1.1"
    ```

2. Segundo, haz una solicitud con `curl`:

    ```bash
    curl -vI --doh-url https://1.1.1.1/dns-query https://privacyguides.org
    ```

3. Después de hacer la solicitud, podemos detener la captura de paquetes con <kbd>CTRL</kbd> + <kbd>C</kbd>.

4. Analiza los resultados en Wireshark:

    ```bash
    wireshark -r /tmp/dns_doh.pcap
    ```

Podemos ver el [establecimiento de conexión](https://es.wikipedia.org/wiki/Protocolo_de_control_de_transmisi%C3%B3n#Establecimiento_de_conexi%C3%B3n) y el [apretón de manos TLS](https://cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake) que ocurre con cualquier conexión cifrada. Al mirar los paquetes de «datos de aplicación» que siguen, ninguno de ellos contiene el dominio que solicitamos ni la dirección IP devuelta.

## Limitaciones del DNS cifrado

En ubicaciones donde hay filtrado de internet (o censura), visitar recursos prohibidos puede tener sus propias consecuencias que deberías considerar en tu [modelo de amenazas](cap-02.md). **No** sugerimos el uso de DNS cifrado para este propósito. Usa [Tor](cap-26-anexo.md) o una [VPN](cap-17-anexo.md) en su lugar. Si estás usando una VPN, deberías usar los servidores DNS de tu VPN. Al usar una VPN, ya estás confiando en ellos con toda tu actividad de red.

Cuando hacemos una búsqueda DNS, generalmente es porque queremos acceder a un recurso. A continuación, discutiremos algunos de los métodos que pueden revelar tus actividades de navegación incluso cuando usas DNS cifrado:

### Dirección IP

La forma más simple de determinar la actividad de navegación podría ser mirar las direcciones IP a las que acceden tus dispositivos. Por ejemplo, si el observador sabe que `privacyguides.org` está en `198.98.54.105`, y tu dispositivo está solicitando datos de `198.98.54.105`, hay muchas probabilidades de que estés visitando Privacy Guides.

Este método solo es útil cuando la dirección IP pertenece a un servidor que solo aloja pocos sitios web. Tampoco es muy útil si el sitio está alojado en una plataforma compartida (por ejemplo, GitHub Pages, Cloudflare Pages, Netlify, WordPress, Blogger, etc.). Tampoco es muy útil si el servidor está alojado detrás de un [proxy inverso](https://es.wikipedia.org/wiki/Proxy_inverso), que es muy común en la internet moderna.

### Indicación de Nombre de Servidor (SNI)

La Indicación de Nombre de Servidor se usa típicamente cuando una dirección IP aloja muchos sitios web. Esto podría ser un servicio como Cloudflare, o alguna otra protección contra [ataques de denegación de servicio](https://es.wikipedia.org/wiki/Ataque_de_denegaci%C3%B3n_de_servicio).

1. Inicia la captura de nuevo con `tshark`. Hemos añadido un filtro con nuestra dirección IP, así que no capturas muchos paquetes:

    ```bash
    tshark -w /tmp/pg.pcap port 443 and host 198.98.54.105
    ```

2. Luego visitamos [https://privacyguides.org](https://privacyguides.org).

3. Después de visitar el sitio web, queremos detener la captura de paquetes con <kbd>CTRL</kbd> + <kbd>C</kbd>.

4. A continuación queremos analizar los resultados:

    ```bash
    wireshark -r /tmp/pg.pcap
    ```

   Veremos el establecimiento de conexión, seguido del apretón de manos TLS para el sitio web de Privacy Guides. Alrededor del frame 5, verás un «Client Hello».

5. Expande el triángulo &#9656; junto a cada campo:

    ```text
    ▸ Capa de seguridad de transporte
      ▸ Capa de registro TLSv1.3: Protocolo de apretón de manos: Client Hello
        ▸ Protocolo de apretón de manos: Client Hello
          ▸ Extensión: server_name (len=22)
            ▸ Extensión de Indicación de Nombre de Servidor
    ```

6. Podemos ver el valor SNI que revela el sitio web que estamos visitando. El comando `tshark` puede darte el valor directamente para todos los paquetes que contienen un valor SNI:

    ```bash
    tshark -r /tmp/pg.pcap -Tfields -Y tls.handshake.extensions_server_name -e tls.handshake.extensions_server_name
    ```

Esto significa que incluso si estamos usando servidores de «DNS cifrado», el dominio probablemente se revelará a través de SNI. El protocolo [TLS v1.3](https://es.wikipedia.org/wiki/Transport_Layer_Security#TLS_1.3) trae consigo [Encrypted Client Hello](https://blog.cloudflare.com/encrypted-client-hello), que evita este tipo de fuga.

Los gobiernos, en particular [China](https://zdnet.com/article/china-is-now-blocking-all-encrypted-https-traffic-using-tls-1-3-and-esni) y [Rusia](https://zdnet.com/article/russia-wants-to-ban-the-use-of-secure-protocols-such-as-tls-1-3-doh-dot-esni), o bien ya han [empezado a bloquear](https://es.wikipedia.org/wiki/Indicaci%C3%B3n_de_nombre_de_servidor#Encrypted_Client_Hello) o han expresado el deseo de hacerlo. Recientemente, Rusia ha [empezado a bloquear sitios web extranjeros](https://github.com/net4people/bbs/issues/108) que usan el estándar [HTTP/3](https://es.wikipedia.org/wiki/HTTP/3). Esto se debe a que el protocolo [QUIC](https://es.wikipedia.org/wiki/QUIC) que es parte de HTTP/3 requiere que `ClientHello` también esté cifrado.

### Protocolo de Estado de Certificado en Línea (OCSP)

Otra forma en que tu navegador puede revelar tus actividades de navegación es con el [Protocolo de Estado de Certificado en Línea](https://es.wikipedia.org/wiki/Protocolo_de_estado_de_certificado_en_l%C3%ADnea). Al visitar un sitio web HTTPS, el navegador podría comprobar si el [certificado](https://es.wikipedia.org/wiki/Certificado_de_clave_p%C3%BAblica) del sitio web ha sido revocado. Esto generalmente se hace a través del protocolo HTTP, lo que significa que **no** está cifrado.

La solicitud OCSP contiene el «[número de serie](https://es.wikipedia.org/wiki/Certificado_de_clave_p%C3%BAblica#Campos_comunes)» del certificado, que es único. Se envía al «respondedor OCSP» para comprobar su estado.

Podemos simular lo que haría un navegador usando el comando [`openssl`](https://es.wikipedia.org/wiki/OpenSSL).

1. Obtén el certificado del servidor y usa [`sed`](https://es.wikipedia.org/wiki/Sed) para quedarte solo con la parte importante y escribirla en un archivo:

    ```bash
    openssl s_client -connect privacyguides.org:443 < /dev/null 2>&1 |
        sed -n '/^-*BEGIN/,/^-*END/p' > /tmp/pg_server.cert
    ```

2. Obtén el certificado intermedio. Las [Autoridades de Certificación (CA)](https://es.wikipedia.org/wiki/Autoridad_de_certificaci%C3%B3n) normalmente no firman un certificado directamente; usan lo que se conoce como un certificado «intermedio».

    ```bash
    openssl s_client -showcerts -connect privacyguides.org:443 < /dev/null 2>&1 |
        sed -n '/^-*BEGIN/,/^-*END/p' > /tmp/pg_and_intermediate.cert
    ```

3. El primer certificado en `pg_and_intermediate.cert` es en realidad el certificado del servidor del paso 1. Podemos usar `sed` de nuevo para eliminar hasta la primera instancia de END:

    ```bash
    sed -n '/^-*END CERTIFICATE-*$/!d;:a n;p;ba' \
        /tmp/pg_and_intermediate.cert > /tmp/intermediate_chain.cert
    ```

4. Obtén el respondedor OCSP para el certificado del servidor:

    ```bash
    openssl x509 -noout -ocsp_uri -in /tmp/pg_server.cert
    ```

   Nuestro certificado muestra el respondedor de certificados de Lets Encrypt.
   Si queremos ver todos los detalles del certificado podemos usar:

    ```bash
    openssl x509 -text -noout -in /tmp/pg_server.cert
    ```

5. Inicia la captura de paquetes:

    ```bash
    tshark -w /tmp/pg_ocsp.pcap -f "tcp port http"
    ```

6. Haz la solicitud OCSP:

    ```bash
    openssl ocsp -issuer /tmp/intermediate_chain.cert \
                 -cert /tmp/pg_server.cert \
                 -text \
                 -url http://r3.o.lencr.org
    ```

7. Abre la captura:

    ```bash
    wireshark -r /tmp/pg_ocsp.pcap
    ```

   Habrá dos paquetes con el protocolo «OCSP»: una «Solicitud» y una «Respuesta». Para la «Solicitud» podemos ver el «número de serie» expandiendo el triángulo &#9656; junto a cada campo:

    ```bash
    ▸ Protocolo de Estado de Certificado en Línea
      ▸ tbsRequest
        ▸ requestList: 1 elemento
          ▸ Solicitud
            ▸ reqCert
              serialNumber
    ```

   Para la «Respuesta» también podemos ver el «número de serie»:

    ```bash
    ▸ Protocolo de Estado de Certificado en Línea
      ▸ responseBytes
        ▸ BasicOCSPResponse
          ▸ tbsResponseData
            ▸ responses: 1 elemento
              ▸ SingleResponse
                ▸ certID
                  serialNumber
    ```

8. O usa `tshark` para filtrar los paquetes por el Número de Serie:

    ```bash
    tshark -r /tmp/pg_ocsp.pcap -Tfields -Y ocsp.serialNumber -e ocsp.serialNumber
    ```

Si el observador de red tiene el certificado público, que está disponible públicamente, pueden emparejar el número de serie con ese certificado y por tanto determinar el sitio que estás visitando desde ahí. El proceso se puede automatizar y puede asociar direcciones IP con números de serie. También es posible comprobar los registros de [Transparencia de Certificados](https://es.wikipedia.org/wiki/Transparencia_de_certificados) para el número de serie.

## ¿Debería usar DNS cifrado?

Hicimos este diagrama de flujo para describir cuándo *deberías* usar DNS cifrado:

``` mermaid
graph TB
    Start[Inicio] --> anonymous{¿Intentando ser<br> anónimo?}
    anonymous--> | Sí | tor(Usar Tor)
    anonymous --> | No | censorship{¿Evitando<br> censura?}
    censorship --> | Sí | vpnOrTor(Usar<br> VPN o Tor)
    censorship --> | No | privacy{¿Quieres privacidad<br> de tu ISP?}
    privacy --> | Sí | vpnOrTor
    privacy --> | No | obnoxious{¿El ISP hace<br> redirecciones<br> molestas?}
    obnoxious --> | Sí | encryptedDNS(Usar<br> DNS cifrado<br> con terceros)
    obnoxious --> | No | ispDNS{¿El ISP admite<br> DNS cifrado?}
    ispDNS --> | Sí | useISP(Usar<br> DNS cifrado<br> con el ISP)
    ispDNS --> | No | nothing(No hacer nada)
```

El DNS cifrado con un tercero solo debería usarse para eludir redirecciones y [bloqueo DNS](https://es.wikipedia.org/wiki/Bloqueo_DNS) básico cuando puedas estar seguro de que no habrá consecuencias, o te interesa un proveedor que hace algún filtrado rudimentario.

[Lista de servidores DNS recomendados](cap-31.md){ .md-button }

## ¿Qué es DNSSEC?

Las [Extensiones de Seguridad del Sistema de Nombres de Dominio](https://es.wikipedia.org/wiki/Extensiones_de_seguridad_para_el_Sistema_de_Nombres_de_Dominio) (DNSSEC) son una función de DNS que autentica las respuestas a las búsquedas de nombres de dominio. No proporciona protecciones de privacidad para esas búsquedas, sino que evita que los atacantes manipulen o envenenen las respuestas a las solicitudes DNS.

En otras palabras, DNSSEC firma digitalmente los datos para ayudar a garantizar su validez. Para asegurar una búsqueda segura, la firma ocurre en cada nivel en el proceso de búsqueda DNS. Como resultado, todas las respuestas de DNS se pueden confiar.

El proceso de firma DNSSEC es similar a alguien firmando un documento legal con un bolígrafo; esa persona firma con una firma única que nadie más puede crear, y un experto judicial puede mirar esa firma y verificar que el documento fue firmado por esa persona. Estas firmas digitales aseguran que los datos no han sido manipulados.

DNSSEC implementa una política de firma digital jerárquica a través de todas las capas de DNS. Por ejemplo, en el caso de una búsqueda de `privacyguides.org`, un servidor DNS raíz firmaría una clave para el servidor de nombres `.org`, y el servidor de nombres `.org` entonces firmaría una clave para el servidor de nombres autoritativo de `privacyguides.org`.

<small>Adaptado de [DNS Security Extensions (DNSSEC) overview](https://cloud.google.com/dns/docs/dnssec) de Google y [DNSSEC: An Introduction](https://blog.cloudflare.com/dnssec-an-introduction) de Cloudflare, ambos licenciados bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0).</small>

## ¿Qué es la minimización QNAME?

Un QNAME es un «nombre cualificado», por ejemplo `discuss.privacyguides.net`. En el pasado, al resolver un nombre de dominio tu resolutor DNS preguntaría a cada servidor en la cadena que proporcione cualquier información que tenga sobre tu consulta completa. En este ejemplo a continuación, tu solicitud para encontrar la dirección IP de `discuss.privacyguides.net` se hace a cada proveedor de servidor DNS:

| Servidor               | Pregunta hecha                              | Respuesta                                    |
|------------------------|---------------------------------------------|---------------------------------------------|
| Servidor raíz          | ¿Cuál es la IP de discuss.privacyguides.net? | No lo sé, pregunta al servidor de .net...          |
| Servidor de .net       | ¿Cuál es la IP de discuss.privacyguides.net? | No lo sé, pregunta al servidor de Privacy Guides... |
| Servidor de Privacy Guides | ¿Cuál es la IP de discuss.privacyguides.net? | ¡5.161.195.190!                              |

Con la «minimización QNAME», tu resolutor DNS ahora solo pregunta por la información justa para encontrar el siguiente servidor en la cadena. En este ejemplo, al servidor raíz solo se le pregunta por la información suficiente para encontrar el servidor de nombres apropiado para el TLD .net, y así sucesivamente, sin saber nunca el dominio completo que estás tratando de visitar:

| Servidor               | Pregunta hecha                                       | Respuesta                          |
|------------------------|------------------------------------------------------|-----------------------------------|
| Servidor raíz          | ¿Cuál es el servidor de nombres para .net?                      | *Proporciona el servidor de .net*          |
| Servidor de .net       | ¿Cuál es el servidor de nombres para privacyguides.net?         | *Proporciona el servidor de Privacy Guides* |
| Servidor de Privacy Guides | ¿Cuál es el servidor de nombres para discuss.privacyguides.net? | ¡Este servidor!                      |
| Servidor de Privacy Guides | ¿Cuál es la IP de discuss.privacyguides.net?          | 5.161.195.190                     |

Aunque este proceso puede ser ligeramente más ineficiente, en este ejemplo ni los servidores de nombres raíz centrales ni los servidores de nombres del TLD reciben nunca información sobre tu consulta *completa*, reduciendo así la cantidad de información que se transmite sobre tus hábitos de navegación. Una descripción técnica adicional se define en [RFC 7816](https://datatracker.ietf.org/doc/html/rfc7816).

## ¿Qué es EDNS Client Subnet (ECS)?

El [EDNS Client Subnet](https://es.wikipedia.org/wiki/EDNS_Client_Subnet) es un método para que un resolutor DNS recursivo especifique una [subred](https://es.wikipedia.org/wiki/Subred) para el [host o cliente](https://es.wikipedia.org/wiki/Cliente_(inform%C3%A1tica)) que está haciendo la consulta DNS.

Está destinado a «acelerar» la entrega de datos dando al cliente una respuesta que pertenece a un servidor que está cerca de ellos, como una [red de entrega de contenido](https://es.wikipedia.org/wiki/Red_de_entrega_de_contenidos), que a menudo se usan en streaming de vídeo y sirviendo aplicaciones web JavaScript.

Esta función conlleva un coste de privacidad, ya que le dice al servidor DNS alguna información sobre la ubicación del cliente, generalmente su red IP. Por ejemplo, si tu dirección IP es `198.51.100.32` el proveedor DNS podría compartir `198.51.100.0/24` con el servidor autoritativo. Algunos proveedores DNS anonimizan estos datos proporcionando otra dirección IP que está aproximadamente cerca de tu ubicación.

Si tienes `dig` instalado puedes probar si tu proveedor DNS da información EDNS a los servidores de nombres DNS con el siguiente comando:

```bash
dig +nocmd -t txt o-o.myaddr.l.google.com +nocomments +noall +answer +stats
```

Ten en cuenta que este comando contactará con Google para la prueba, y devolverá tu IP así como la información de subred cliente EDNS. Si quieres probar otro resolutor DNS puedes especificar su IP, para probar `9.9.9.11` por ejemplo:

```bash
dig +nocmd @9.9.9.11 -t txt o-o.myaddr.l.google.com +nocomments +noall +answer +stats
```

Si los resultados incluyen un segundo registro TXT edns0-client-subnet (como se muestra a continuación), entonces tu servidor DNS está pasando información EDNS. La IP o red mostrada después es la información precisa que fue compartida con Google por tu proveedor DNS.

```text
o-o.myaddr.l.google.com. 60 IN TXT "198.51.100.32"
o-o.myaddr.l.google.com. 60 IN TXT "edns0-client-subnet 198.51.100.0/24"
;; Query time: 64 msec
;; SERVER: 9.9.9.11#53(9.9.9.11)
;; WHEN: Wed Mar 13 10:23:08 CDT 2024
;; MSG SIZE  rcvd: 130
```
