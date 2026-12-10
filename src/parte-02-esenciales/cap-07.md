---
fuente: "upstream/privacyguides.org/docs/basics/passwords-overview.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
titulo: "Introducción a las contraseñas"
icon: material/form-textbox-password
descripcion: Estos son algunos consejos y trucos sobre cómo crear las contraseñas más robustas y mantener tus cuentas seguras.
---

<!--
SPDX-FileCopyrightText: 2022-2026 Jonah Aragon
SPDX-FileCopyrightText: 2022-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

Las contraseñas son una parte esencial de nuestra vida digital cotidiana. Las usamos para proteger nuestras cuentas, nuestros dispositivos y nuestros secretos. A pesar de ser a menudo lo único que se interpone entre nosotros y un adversario que va tras nuestra información privada, no se les dedica mucha atención, lo que a menudo lleva a la gente a usar contraseñas que pueden adivinarse o forzarse con facilidad por fuerza bruta.

## Mejores prácticas

### Usa contraseñas únicas para cada servicio

Imagina esto: te registras en una cuenta con el mismo correo electrónico y contraseña en varios servicios en línea. Si uno de esos proveedores de servicios es malicioso, o su servicio sufre una filtración de datos que expone tu contraseña en un formato no cifrado, todo lo que tendría que hacer un actor malicioso es probar esa combinación de correo y contraseña en múltiples servicios populares hasta que tenga éxito. No importa lo robusta que sea esa contraseña, porque ya la tienen.

Esto se denomina [relleno de credenciales](https://es.wikipedia.org/wiki/Ataque_de_relleno_de_credenciales) (credential stuffing), y es una de las formas más comunes en que los actores maliciosos pueden comprometer tus cuentas. Para evitarlo, asegúrate de no reutilizar nunca tus contraseñas.

### Usa contraseñas generadas aleatoriamente

==**Nunca** deberías depender de ti mismo para inventar una buena contraseña.== Recomendamos usar [contraseñas generadas aleatoriamente](#contrasenas) o [frases de paso diceware](#frases-de-paso-diceware) con entropía suficiente para proteger tus cuentas y dispositivos.

Todos nuestros [gestores de contraseñas recomendados](cap-08.md) incluyen un generador de contraseñas integrado que puedes usar.

### Rotación de contraseñas

Deberías evitar cambiar las contraseñas que tienes que recordar (como la contraseña maestra de tu gestor de contraseñas) con demasiada frecuencia a menos que tengas razones para creer que ha sido comprometida, ya que cambiarla demasiado a menudo te expone al riesgo de olvidarla.

Cuando se trata de contraseñas que no tienes que recordar (como las contraseñas almacenadas dentro de tu gestor de contraseñas), si tu [modelo de amenazas](cap-02.md) lo requiere, recomendamos repasar las cuentas importantes (especialmente las cuentas que no usan autenticación multifactor) y cambiar su contraseña cada pocos meses, por si han sido comprometidas en una filtración de datos que aún no se ha hecho pública. La mayoría de los gestores de contraseñas te permiten establecer una fecha de caducidad para tu contraseña para facilitar esta gestión.

<div class="admonition tip" markdown>
<p class="admonition-title">Comprobación de filtraciones de datos</p>

Si tu gestor de contraseñas te permite comprobar contraseñas comprometidas, asegúrate de hacerlo y cambia rápidamente cualquier contraseña que pueda haber sido expuesta en una filtración de datos. Alternativamente, podrías seguir el [feed de últimas filtraciones de Have I Been Pwned](https://feeds.feedburner.com/HaveIBeenPwnedLatestBreaches) con la ayuda de un [agregador de noticias](cap-42.md).

</div>

## Crear contraseñas robustas

### Contraseñas

Muchos servicios imponen ciertos criterios cuando se trata de contraseñas, incluyendo una longitud mínima o máxima, así como qué caracteres especiales, si los hay, se pueden usar. Deberías usar el generador de contraseñas integrado de tu gestor de contraseñas para crear contraseñas que sean lo más largas y complejas que el servicio permita, incluyendo letras mayúsculas y minúsculas, números y caracteres especiales.

Si necesitas una contraseña que puedas memorizar, recomendamos una [frase de paso diceware](#frases-de-paso-diceware).

### Frases de paso Diceware

Diceware es un método para crear frases de paso que son fáciles de recordar, pero difíciles de adivinar.

Las frases de paso diceware son una gran opción cuando necesitas memorizar o introducir manualmente tus credenciales, como para la contraseña maestra de tu gestor de contraseñas o la contraseña de cifrado de tu dispositivo.

Un ejemplo de frase de paso diceware es `viewable fastness reluctant squishy seventeen shown pencil`.

Para generar una frase de paso diceware usando dados reales, sigue estos pasos:

<div class="admonition Note" markdown>
<p class="admonition-title">Nota</p>

Estas instrucciones asumen que estás usando la [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) para generar la frase de paso, que requiere cinco lanzamientos de dado por palabra. Otras listas de palabras pueden requerir más o menos lanzamientos por palabra, y pueden requerir una cantidad diferente de palabras para lograr la misma entropía.

</div>

1. Lanza un dado de seis caras cinco veces, anotando el número después de cada lanzamiento.

2. Como ejemplo, digamos que lanzaste `2-5-2-6-6`. Busca en la [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) la palabra que corresponde a `25266`.

3. Encontrarás la palabra `encrypt`. Escribe esa palabra.

4. Repite este proceso hasta que tu frase de paso tenga tantas palabras como necesites, que deberías separar con un espacio.

<div class="admonition warning" markdown>
<p class="admonition-title">Importante</p>

**No** deberías volver a lanzar palabras hasta que obtengas una combinación de palabras que te agrade. El proceso debe ser completamente aleatorio.

</div>

Si no tienes acceso o prefieres no usar dados reales, puedes usar el generador de contraseñas integrado de tu gestor de contraseñas, ya que la mayoría tiene la opción de generar frases de paso diceware además de contraseñas normales. Recomendamos establecer la longitud de la frase de paso generada en al menos 6 palabras.

También recomendamos usar la [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) para generar tus frases de paso diceware, ya que ofrece exactamente la misma seguridad que la lista original, mientras contiene palabras que son más fáciles de memorizar. También hay [listas de palabras en diferentes idiomas](https://theworld.com/~reinhold/diceware.html#Diceware%20in%20Other%20Languages|outline), si no quieres que tu frase de paso esté en inglés.

<details class="note" markdown>
<summary>Explicación de la entropía y la fortaleza de las frases de paso diceware</summary>

Para demostrar lo robustas que son las frases de paso diceware, usaremos la aforementioned frase de paso de siete palabras (`viewable fastness reluctant squishy seventeen shown pencil`) y la [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) como ejemplo.

Una métrica para determinar la fortaleza de una frase de paso diceware es cuánta entropía tiene. La entropía por palabra en una frase de paso diceware se calcula como <math>
  <mrow>
    <msub>
      <mtext>log</mtext>
      <mn>2</mn>
    </msub>
    <mo form="prefix" stretchy="false">(</mo>
    <mtext>PalabrasEnLista</mtext>
    <mo form="postfix" stretchy="false">)</mo>
  </mrow>
</math> y la entropía total de la frase de paso se calcula como: <math>
  <mrow>
    <msub>
      <mtext>log</mtext>
      <mn>2</mn>
    </msub>
    <mo form="prefix" stretchy="false">(</mo>
    <msup>
      <mtext>PalabrasEnLista</mtext>
      <mtext>PalabrasEnFrase</mtext>
    </msup>
    <mo form="postfix" stretchy="false">)</mo>
  </mrow>
</math>

Por tanto, cada palabra en la aforementioned lista resulta en ~12,9 bits de entropía (<math>
  <mrow>
    <msub>
      <mtext>log</mtext>
      <mn>2</mn>
    </msub>
    <mo form="prefix" stretchy="false">(</mo>
    <mn>7776</mn>
    <mo form="postfix" stretchy="false">)</mo>
  </mrow>
</math>), y una frase de paso de siete palabras derivada de ella tiene ~90,47 bits de entropía (<math>
  <mrow>
    <msub>
      <mtext>log</mtext>
      <mn>2</mn>
    </msub>
    <mo form="prefix" stretchy="false">(</mo>
    <msup>
      <mn>7776</mn>
      <mn>7</mn>
    </msup>
    <mo form="postfix" stretchy="false">)</mo>
  </mrow>
</math>).

La [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) contiene 7776 palabras únicas. Para calcular la cantidad de posibles frases de paso, todo lo que tenemos que hacer es <math>
  <msup>
    <mtext>PalabrasEnLista</mtext>
    <mtext>PalabrasEnFrase</mtext>
  </msup>
</math>, o en nuestro caso, <math><msup><mn>7776</mn><mn>7</mn></msup></math>.

Pongámoslo todo en perspectiva: una frase de paso de siete palabras usando la [gran lista de palabras de la EFF](https://eff.org/files/2016/07/18/eff_large_wordlist.txt) es una de ~1.719.070.799.748.422.500.000.000.000 posibles frases de paso.

De media, se necesita probar el 50% de todas las combinaciones posibles para adivinar tu frase. Teniendo eso en cuenta, incluso si tu adversario es capaz de ~1.000.000.000.000 intentos por segundo, todavía le llevaría ~27.255.689 años adivinar tu frase de paso. Ese es el caso incluso si son ciertas las siguientes cosas:

- Tu adversario sabe que usaste el método diceware.
- Tu adversario sabe la lista de palabras específica que usaste.
- Tu adversario sabe cuántas palabras contiene tu frase de paso.

</details>

Para resumirlo, las frases de paso diceware son tu mejor opción cuando necesitas algo que sea tanto fácil de recordar *como* excepcionalmente robusto.

## Almacenar contraseñas

### Gestores de contraseñas

La mejor manera de almacenar tus contraseñas es usando un gestor de contraseñas. Te permiten almacenar tus contraseñas en un archivo o en la nube y protegerlas con una única contraseña maestra. De esa manera, solo tendrás que recordar una contraseña robusta, que te permite acceder al resto.

Hay muchas buenas opciones entre las que elegir, tanto basadas en la nube como locales. Elige uno de nuestros gestores de contraseñas recomendados y úsalo para establecer contraseñas robustas en todas tus cuentas. Recomendamos asegurar tu gestor de contraseñas con una [frase de paso diceware](#frases-de-paso-diceware) compuesta por al menos siete palabras.

[Lista de gestores de contraseñas recomendados](cap-08.md){ .md-button }

<div class="admonition warning" markdown>
<p class="admonition-title">No coloques tus contraseñas y tokens TOTP dentro del mismo gestor de contraseñas</p>

Al usar [códigos TOTP como autenticación multifactor](cap-09.md#contrasena-de-un-solo-uso-basada-en-el-tiempo-totp), la mejor práctica de seguridad es mantener tus códigos TOTP en una [aplicación separada](cap-09-anexo.md).

Almacenar tus tokens TOTP en el mismo lugar que tus contraseñas, aunque sea cómodo, reduce las cuentas a un solo factor en caso de que un adversario obtenga acceso a tu gestor de contraseñas.

Además, no recomendamos almacenar códigos de recuperación de un solo uso en tu gestor de contraseñas. Estos deberían almacenarse por separado, como en un contenedor cifrado en un dispositivo de almacenamiento sin conexión.

</div>

### Copias de seguridad

Deberías almacenar una copia de seguridad [cifrada](cap-44.md) de tus contraseñas en múltiples dispositivos de almacenamiento o en un proveedor de almacenamiento en la nube. Esto puede ayudarte a acceder a tus contraseñas si le ocurre algo a tu dispositivo principal o al servicio que estás usando.
