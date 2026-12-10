---
fuente: "upstream/privacyguides.org/docs/ai-chat.md"
estado: traducido
ultima-sync: "b8fe881"
traduccion: "2026-12-10"
---

---
meta_title: "Chat de IA recomendado: alternativas privadas a ChatGPT - Privacy Guides"
title: "Chat de IA"
icon: material/assistant
description: A diferencia de ChatGPT de OpenAI y sus competidores de grandes tecnológicas, estas herramientas de IA se ejecutan localmente para que tus datos nunca salgan de tu dispositivo de escritorio.
cover: ai-chatbots.webp
---

<!--
SPDX-FileCopyrightText: 2025-2026 Jonah Aragon
SPDX-FileCopyrightText: 2024-2026 The Privacy Guides contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->

<small>Protege frente a la(s) siguiente(s) amenaza(s):</small>

- [:material-server-network: Proveedores de servicios](cap-03.md#privacidad-frente-a-los-proveedores-de-servicios){ .pg-teal }
- [:material-account-cash: Capitalismo de vigilancia](cap-03.md#la-vigilancia-como-modelo-de-negocio){ .pg-brown }
- [:material-close-outline: Censura](cap-03.md#evitar-la-censura){ .pg-blue-gray }

El uso del **chat de IA**, también conocido como Modelos de Lenguaje de Gran Tamaño (LLM, por sus siglas en inglés), se ha vuelto cada vez más común desde el lanzamiento de ChatGPT en 2022. Los LLM pueden ayudarnos a escribir mejor, comprender temas desconocidos o responder una amplia gama de preguntas. Funcionan prediciendo estadísticamente la siguiente palabra de sus respuestas a partir de una vasta cantidad de datos extraídos de la web.

## Preocupaciones de privacidad sobre los LLM

Sin embargo, los datos utilizados para entrenar modelos de IA incluyen una enorme cantidad de datos públicos extraídos de la web, que pueden incluir información sensible como nombres y direcciones. El software de IA basado en la nube a menudo [recopila tus entradas](https://openai.com/policies/row-privacy-policy), lo que significa que tus conversaciones no son privadas para ellos. Esta práctica también introduce un riesgo de filtraciones de datos. Además, existe una posibilidad real de que un LLM filtre tu información de chat privada en futuras conversaciones con otros usuarios.

Si te preocupan estas prácticas, puedes negarte a usar IA o utilizar [modelos realmente de código abierto](https://proton.me/blog/how-to-build-privacy-first-ai) que publican y permiten inspeccionar sus conjuntos de datos de entrenamiento. Un ejemplo de este tipo de modelo es [OLMoE](https://allenai.org/blog/olmoe-an-open-small-and-state-of-the-art-mixture-of-experts-model-c258432d0514), creado por [Ai2](https://allenai.org/open-data).

Como alternativa, puedes ejecutar modelos de IA localmente para que tus datos nunca salgan de tu dispositivo y, por tanto, nunca se compartan con terceros. Como tal, los modelos locales son una alternativa más privada y segura a las soluciones basadas en la nube y te permiten compartir información sensible con el modelo de IA sin preocupaciones.

## Modelos de IA

### Hardware para modelos de IA locales

Los modelos locales también son bastante accesibles. Es posible ejecutar modelos más pequeños a menor velocidad con tan solo 8 GB de RAM. El uso de hardware más potente, como una GPU dedicada con suficiente VRAM o un sistema moderno con memoria LPDDR5X rápida, ofrece la mejor experiencia.

Los LLM se pueden diferenciar generalmente por el número de parámetros, que puede variar entre 1.300 millones y 405.000 millones en los modelos de código abierto disponibles para usuarios finales. Por ejemplo, los modelos de menos de 6.700 millones de parámetros solo son útiles para tareas básicas como resúmenes de texto, mientras que los modelos de entre 7.000 y 13.000 millones son un gran compromiso entre calidad y velocidad. Los modelos con capacidades de razonamiento avanzado suelen estar en torno a los 70.000 millones.

Para hardware de consumo, generalmente si recomienda usar [modelos cuantizados](https://huggingface.co/docs/optimum/en/concept_guides/quantization) para obtener el mejor equilibrio entre calidad del modelo y rendimiento. Consulta la tabla siguiente para obtener información más precisa sobre los requisitos típicos de los diferentes tamaños de modelos cuantizados.

| Tamaño del modelo (en parámetros) | RAM mínima | Procesador mínimo |
|---|---|---|
| 7.000 millones | 8 GB | CPU moderna (compatible con AVX2) |
| 13.000 millones | 16 GB | CPU moderna (compatible con AVX2) |
| 70.000 millones | 72 GB | GPU con VRAM |

Para ejecutar IA localmente, necesitas tanto un modelo de IA como un cliente de IA.

### Elegir un modelo

Hay muchos modelos con licencias permisivas disponibles para descargar. [Hugging Face](https://huggingface.co/models) es una plataforma que te permite explorar, investigar y descargar modelos en formatos comunes como [GGUF](https://huggingface.co/docs/hub/en/gguf). Las empresas que proporcionan buenos modelos de pesos abiertos incluyen grandes nombres como Mistral, Meta, Microsoft y Google. Sin embargo, también hay muchos modelos de la comunidad y modelos [ajustados](https://en.wikipedia.org/wiki/Fine-tuning_(deep_learning)) disponibles. Como se mencionó anteriormente, los modelos cuantizados ofrecen el mejor equilibrio entre calidad del modelo y rendimiento para quienes utilizan hardware de consumo.

Para ayudarte a elegir un modelo que se ajuste a tus necesidades, puedes consultar marcadores de referencia (leaderboards) y pruebas comparativas (benchmarks). El marcador de referencia más utilizado es [LM Arena](https://lmarena.ai), dirigido por la comunidad. Además, el [OpenLLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) se centra en el rendimiento de los modelos de pesos abiertos en pruebas comunes como [MMLU-Pro](https://arxiv.org/abs/2406.01574). También existen pruebas especializadas que miden factores como la [inteligencia emocional](https://eqbench.com), la ["inteligencia general sin censura"](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard) y [muchos otros](https://nebuly.com/blog/llm-leaderboards).

## Clientes de chat de IA

| Característica | [Kobold.cpp](#koboldcpp) | [Ollama](#ollama-cli) | [Llamafile](#llamafile) |
|---|---|---|---|
| Soporte de GPU | :material-check:{ .pg-green } | :material-check:{ .pg-green } | :material-check:{ .pg-green } |
| Generación de imágenes | :material-check:{ .pg-green } | :material-close:{ .pg-red } | :material-close:{ .pg-red } |
| Reconocimiento de voz | :material-check:{ .pg-green } | :material-close:{ .pg-red } | :material-close:{ .pg-red } |
| Descarga automática de modelos | :material-close:{ .pg-red } | :material-check:{ .pg-green } | :material-alert-outline:{ .pg-orange } Pocos modelos disponibles |
| Parámetros personalizados | :material-check:{ .pg-green } | :material-close:{ .pg-red } | :material-check:{ .pg-green } |
| Multiplataforma | :material-check:{ .pg-green } | :material-check:{ .pg-green } | :material-alert-outline:{ .pg-orange } Limitaciones de tamaño en Windows |

### Kobold.cpp

<div class="admonition recommendation" markdown>

![Kobold.cpp Logo](assets/images/ai-chat/kobold.png){align=right}

**Kobold.cpp** es un cliente de IA que se ejecuta localmente en tu ordenador Windows, Mac o Linux. Es una excelente opción si buscas una personalización y ajustes avanzados, por ejemplo para fines de rol.

Además de admitir una amplia gama de modelos de texto, Kobold.cpp también admite generadores de imágenes como [Stable Diffusion](https://stability.ai/stable-image) y herramientas de reconocimiento automático de voz como [Whisper](https://github.com/ggerganov/whisper.cpp).

[:octicons-repo-16: Repositorio](https://github.com/LostRuins/koboldcpp#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/LostRuins/koboldcpp/wiki){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/LostRuins/koboldcpp){ .card-link title="Código fuente" }
[:octicons-lock-16:](https://github.com/LostRuins/koboldcpp/blob/2f3597c29abea8b6da28f21e714b6b24a5aca79b/SECURITY.md){ .card-link title="Política de seguridad" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://github.com/LostRuins/koboldcpp/releases)
- [:simple-apple: macOS](https://github.com/LostRuins/koboldcpp/releases)
- [:simple-linux: Linux](https://github.com/LostRuins/koboldcpp/releases)

</details>

</div>

<div class="admonition info" markdown>
<p class="admonition-title">Problemas de compatibilidad</p>

Kobold.cpp puede no funcionar en ordenadores sin soporte AVX/AVX2.

</div>

Kobold.cpp te permite modificar parámetros como la temperatura del modelo de IA y el prompt del sistema del chat de IA. También admite la creación de un túnel de red para acceder a modelos de IA desde otros dispositivos, como tu teléfono.

### Ollama (CLI)

<div class="admonition recommendation" markdown>

![Ollama Logo](assets/images/ai-chat/ollama.png){align=right}

**Ollama** es un asistente de IA de línea de comandos disponible en macOS, Linux y Windows. Ollama es una gran opción si buscas un cliente de IA fácil de usar, ampliamente compatible y rápido gracias a su uso de inferencia y otras técnicas. Tampoco requiere ninguna configuración manual.

Además de admitir una amplia gama de modelos de texto, Ollama admite modelos de visión como [LLaVA](https://github.com/haotian-liu/LLaVA) y [Llama 3.2 Vision](https://ollama.com/library/llama3.2-vision) de Meta, que pueden procesar imágenes junto con texto.

[:octicons-home-16: Página principal](https://ollama.com){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/ollama/ollama#readme){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/ollama/ollama){ .card-link title="Código fuente" }
[:octicons-lock-16:](https://github.com/ollama/ollama/blob/a14f76491d694b2f5a0dec6473514b7f93beeea0/SECURITY.md){ .card-link title="Política de seguridad" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://ollama.com/download/windows)
- [:simple-apple: macOS](https://ollama.com/download/mac)
- [:simple-linux: Linux](https://ollama.com/download/linux)

</details>

</div>

Ollama simplifica el proceso de configurar un chat de IA local descargando automáticamente el modelo de IA que quieres usar. Por ejemplo, ejecutar `ollama run llama3.2` descargará y ejecutará automáticamente el modelo Llama 3.2. Además, Ollama mantiene su propia [biblioteca de modelos](https://ollama.com/library) donde aloja los archivos de varios modelos de IA. Esto garantiza que los modelos se verifiquen tanto en rendimiento como en seguridad, eliminando la necesidad de verificar manualmente la autenticidad del modelo.

### Llamafile

<div class="admonition recommendation" markdown>

![Llamafile Logo](assets/images/ai-chat/llamafile.webp){align=right}

**Llamafile** es un ejecutable ligero de un solo archivo que permite a los usuarios ejecutar LLM localmente en sus propios ordenadores sin ninguna configuración. Está [respaldado por Mozilla](https://hacks.mozilla.org/2023/11/introducing-llamafile) y está disponible en Linux, macOS y Windows.

Llamafile también admite LLaVA. Sin embargo, no admite reconocimiento de voz ni generación de imágenes.

[:octicons-repo-16: Repositorio](https://github.com/Mozilla-Ocho/llamafile#readme){ .md-button .md-button--primary }
[:octicons-info-16:](https://github.com/Mozilla-Ocho/llamafile#quickstart){ .card-link title="Documentación" }
[:octicons-code-16:](https://github.com/Mozilla-Ocho/llamafile){ .card-link title="Código fuente" }
[:octicons-lock-16:](https://github.com/Mozilla-Ocho/llamafile#security){ .card-link title="Política de seguridad" }

<details class="downloads" markdown>
<summary>Descargas</summary>

- [:fontawesome-brands-windows: Windows](https://github.com/Mozilla-Ocho/llamafile#quickstart)
- [:simple-apple: macOS](https://github.com/Mozilla-Ocho/llamafile#quickstart)
- [:simple-linux: Linux](https://github.com/Mozilla-Ocho/llamafile#quickstart)

</details>

</div>

Mozilla ha puesto llamafiles a disposición solo para algunos modelos de Llama y Mistral, mientras que hay pocos llamafiles de terceros disponibles. Además, Windows limita los archivos `.exe` a 4 GB, y la mayoría de los modelos son más grandes que eso.

Para sortear estos problemas, puedes [cargar pesos externos](https://github.com/Mozilla-Ocho/llamafile#using-llamafile-with-external-weights).

## Descargar modelos de forma segura

Si utilizas un cliente de IA que mantiene su propia biblioteca de archivos de modelos (como [Ollama](#ollama-cli) y [Llamafile](#llamafile)), deberías descargarlos desde allí. Sin embargo, si quieres descargar modelos que no están presentes en su biblioteca, o usar un cliente de IA que no mantiene su propia biblioteca (como [Kobold.cpp](#koboldcpp)), tendrás que tomar medidas adicionales para garantizar que el modelo de IA que descargas sea seguro y legítimo.

Recomendamos descargar archivos de modelos desde Hugging Face, ya que proporciona varias funciones para verificar que tu descarga sea genuina y segura de usar.

Para comprobar la autenticidad y seguridad del modelo, busca:

- Tarjetas de modelo con documentación clara
- Una insignia de organización verificada
- Reseñas de la comunidad y estadísticas de uso
- Una insignia «Safe» junto al archivo del modelo (solo en Hugging Face)
- Sumas de verificación coincidentes[^1]
    - En Hugging Face, puedes encontrar el hash haciendo clic en un archivo de modelo y buscando el botón **Copy SHA256** debajo. Deberías comparar esta suma de verificación con la del archivo del modelo que has descargado.

Un modelo descargado generalmente es seguro si cumple todas las comprobaciones anteriores.

## Criterios

Ten en cuenta que no estamos afiliados a ninguno de los proyectos que recomendamos. Además de [nuestros criterios estándar](cap-64.md), hemos desarrollado un conjunto claro de requisitos que nos permiten proporcionar recomendaciones objetivas. Te sugerimos familiarizarte con esta lista antes de elegir usar un proyecto, y realizar tu propia investigación para asegurarte de que es la elección adecuada para ti.

### Requisitos mínimos

- Debe ser de código abierto.
- No debe transmitir datos personales, incluidos los datos del chat.
- Debe ser multiplataforma.
- No debe requerir una GPU.
- Debe admitir inferencia rápida acelerada por GPU.
- No debe requerir conexión a internet.

### Caso óptimo

Nuestros criterios de caso óptimo representan lo que *nos* gustaría ver en el proyecto perfecto de esta categoría. Nuestras recomendaciones pueden no incluir todas o alguna de estas funcionalidades, pero las que sí las incluyen pueden clasificarse mejor que otras en esta página.

- Debería ser fácil de descargar e instalar, por ejemplo, con un proceso de instalación en un solo clic.
- Debería tener una opción de descarga de modelos integrada.
- El usuario debería poder modificar los parámetros del LLM, como su prompt del sistema o la temperatura.

*[LLaVA]: Large Language and Vision Assistant (modelo de IA multimodal)
*[LLM]: Large Language Model (modelo de IA como ChatGPT)
*[LLMs]: Large Language Models (modelos de IA como ChatGPT)
*[open-weights models]: modelos de IA que cualquiera puede descargar y usar, pero cuyos datos de entrenamiento o algoritmos subyacentes son propietarios.
*[system prompt]: las instrucciones generales que un humano da para guiar cómo debe operar un chat de IA.
*[temperature]: parámetro utilizado en modelos de IA para controlar el nivel de aleatoriedad y creatividad en el texto generado.

[^1]: Una suma de verificación de archivo es un tipo de huella digital contra manipulaciones. Un desarrollador suele proporcionar una suma de verificación en un archivo de texto que se puede descargar por separado o en la propia página de descarga. Verificar que la suma de verificación del archivo que has descargado coincide con la proporcionada por el desarrollador ayuda a garantizar que el archivo es genuino y no ha sido manipulado durante la transmisión. Puedes usar comandos como `sha256sum` en Linux y macOS, o `certutil -hashfile archivo SHA256` en Windows para generar la suma de verificación del archivo descargado.
