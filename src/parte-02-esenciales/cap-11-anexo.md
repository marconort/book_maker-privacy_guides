---
fuente: "upstream/privacyguides.org/docs/mobile-phones.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Teléfonos móviles"
icon: material/cellphone-check
descripcion: Estos dispositivos móviles proporcionan el mejor soporte de seguridad hardware para sistemas operativos Android personalizados.
---

<!--
SPDX-FileCopyrightText: 2021-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege contra la(s) siguiente(s) amenaza(s):</small>

- [:material-target-account: Ataques dirigidos](cap-03.md#ataques-contra-individuos-especificos){ .pg-red }
- [:material-bug-outline: Ataques pasivos](cap-03.md#seguridad-y-privacidad){ .pg-orange }

La mayoría de los **teléfonos móviles** reciben ventanas de actualizaciones de seguridad cortas o limitadas de los OEM; después de que estos dispositivos alcanzan el final de su período de soporte, **no** pueden considerarse seguros, ya que ya no reciben actualizaciones de firmware o de seguridad de controladores.

Los dispositivos móviles listados aquí proporcionan una vida útil prolongada de actualizaciones de seguridad garantizadas y te permiten instalar un sistema operativo personalizado sin violar el modelo de seguridad de Android.

[Distribuciones Android recomendadas :material-arrow-right-drop-circle:](cap-23-anexo-a.md){ .md-button .md-button--primary } [Detalles sobre la seguridad de Android :material-arrow-right-drop-circle:](cap-22.md#protecciones-de-seguridad){ .md-button }

<div class="admonition warning" markdown>
<p class="admonition-title">Advertencia</p>

Los dispositivos en fin de vida (como los dispositivos de «soporte extendido» de GrapheneOS) no tienen parches de seguridad completos (actualizaciones de firmware) debido a que el OEM ha discontinuado el soporte. Estos dispositivos no pueden considerarse completamente seguros independientemente del software instalado.

</div>

## Consejo general de compra

Al comprar un dispositivo, recomendamos obtener uno lo más nuevo posible. El software y el firmware de los dispositivos móviles solo tienen soporte durante un tiempo limitado, por lo que comprar nuevo extiende esa vida útil tanto como sea posible.

Evita comprar teléfonos a operadores de red móvil. Estos a menudo tienen un **bloqueo de bootloader** y no admiten el [desbloqueo OEM](https://source.android.com/devices/bootloader/locking_unlocking). Estas variantes de teléfono te impedirán instalar cualquier tipo de distribución Android alternativa.

Sé muy **cuidadoso** al comprar teléfonos de segunda mano en mercados en línea. Comprueba siempre la reputación del vendedor. Si el dispositivo es robado, existe la posibilidad de que haya sido introducido en la [base de datos IMEI](https://gsma.com/get-involved/working-groups/terminal-steering-group/imei-database). También existe un riesgo asociado a que se te asocie con la actividad del propietario anterior.

Algunos consejos más sobre dispositivos Android y compatibilidad del sistema operativo:

- No compres dispositivos que hayan alcanzado o estén cerca de su fin de vida; el fabricante debe proporcionar actualizaciones de firmware adicionales.
- No compres teléfonos precargados con LineageOS o /e/ OS ni ningún teléfono Android sin el soporte adecuado de [Arranque Verificado](https://source.android.com/security/verifiedboot) y actualizaciones de firmware. Estos dispositivos tampoco tienen forma de que compruebes si han sido manipulados.
- En resumen, si un dispositivo no está listado aquí, probablemente haya una buena razón. ¡Consulta nuestro [foro](https://discuss.privacyguides.net) para encontrar detalles!

## Google Pixel

Los teléfonos Google Pixel son los **únicos** dispositivos que recomendamos para su compra. Los teléfonos Pixel tienen una seguridad hardware más robusta que cualquier otro dispositivo Android actualmente en el mercado, debido al soporte adecuado de AVB para sistemas operativos de terceros y a los chips de seguridad personalizados [Titan](https://security.googleblog.com/2021/10/pixel-6-setting-new-standard-for-mobile.html) de Google que actúan como Elemento Seguro.

<div class="admonition recommendation" markdown>

![Google Pixel 6](assets/images/android/google-pixel.png){ align=right }

Los dispositivos **Google Pixel** son conocidos por tener buena seguridad y admitir adecuadamente el [Arranque Verificado](https://source.android.com/security/verifiedboot), incluso al instalar sistemas operativos personalizados.

A partir del **Pixel 8** y **8 Pro**, los dispositivos Pixel reciben un mínimo de 7 años de actualizaciones de seguridad garantizadas, asegurando una vida útil mucho más larga en comparación con los 2-5 años que los OEM competidores suelen ofrecer típicamente.

[:material-shopping: Tienda](https://store.google.com/category/phones){ .md-button .md-button--primary }

</div>

### Seguridad hardware

Los Elementos Seguros como el Titan M2 son más limitados que el Entorno de Ejecución de Confianza (TEE) del procesador usado por la mayoría de los otros teléfonos, ya que solo se usan para almacenamiento de secretos, atestación hardware y limitación de tasa, no para ejecutar programas «de confianza». Los teléfonos sin Elemento Seguro tienen que usar el TEE para *todas* esas funciones, resultando en una superficie de ataque mayor.

Los teléfonos Google Pixel usan un sistema operativo TEE llamado Trusty que es [de código abierto](https://source.android.com/security/trusty#whyTrusty), a diferencia de muchos otros teléfonos.

La serie Pixel 8 y posteriores admite la Extensión de Etiquetado de Memoria (MTE) de ARM ([MTE](https://developer.arm.com/documentation/108035/0100/Introduction-to-the-Memory-Tagging-Extension)), una mejora de seguridad hardware que reduce drásticamente la probabilidad de que ocurran exploits a través de errores de corrupción de memoria. El sistema operativo Pixel de fábrica te permite activar MTE para aplicaciones compatibles a través del Programa de Protección Avanzada de Google o mediante una opción de desarrollador, pero su usabilidad es bastante limitada. [GrapheneOS](cap-23-anexo-a.md#grapheneos), un sistema operativo Android alternativo que recomendamos, mejora enormemente la usabilidad y cobertura de MTE en su implementación de la función.

### Comprar un Google Pixel

Algunos consejos más para comprar un Google Pixel:

- Si buscas una ganga en un dispositivo Pixel, sugerimos comprar un modelo «**a**», justo después de que se lance el siguiente flagship. Normalmente hay descuentos disponibles porque Google estará tratando de liquidar su stock.
- Considera las opciones de igualación de precios y ofertas especiales ofrecidas en tiendas físicas.
- Mira los sitios comunitarios de ofertas en línea de tu país. Estos pueden avisarte de buenas ventas.
- Google proporciona una lista que muestra el [ciclo de soporte](https://support.google.com/nexus/answer/4457705) para cada uno de sus dispositivos. El precio por día de un dispositivo se puede calcular como:
  <math xmlns="http://www.w3.org/1998/Math/MathML" display="inline" class="tml-display" style="display:inline math;">
  <mfrac>
  <mtext>Coste</mtext>
  <mrow>
  <mtext>Fecha de fin de vida</mtext>
  <mo>−</mo>
  <mtext>Fecha actual</mtext>
  </mrow>
  </mfrac>
  </math>
  , lo que significa que cuanto más uses el dispositivo, menor será el coste por día.
- Si el Pixel no está disponible en tu región, el [NitroPhone](https://shop.nitrokey.com/shop) se puede enviar a nivel mundial.

La instalación de GrapheneOS en un teléfono Pixel es fácil con su [instalador web](https://grapheneos.org/install/web). Si no te sientes cómodo haciéndolo tú mismo y estás dispuesto a gastar un poco de dinero extra, echa un vistazo al [NitroPhone](https://shop.nitrokey.com/shop), ya que vienen precargados con GrapheneOS de la reputada empresa [Nitrokey](https://nitrokey.com/about).

## Criterios

**Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos.** Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos para permitirnos proporcionar recomendaciones objetivas. Te sugerimos que te familiarices con esta lista antes de elegir usar un proyecto, y que realices tu propia investigación para asegurarte de que es la elección correcta para ti.

- Debe admitir al menos uno de nuestros sistemas operativos personalizados recomendados.
- Debe venderse actualmente nuevo en tiendas.
- Debe recibir un mínimo de 5 años de actualizaciones de seguridad.
- Debe tener hardware de elemento seguro dedicado.
