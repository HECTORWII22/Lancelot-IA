# LANCELOT AI

**Proyecto experimental de inteligencia artificial desarrollado por R.E.H.J Company.**

LANCELOT se construye por etapas. La dirección actual prioriza desarrollar y comprender nuestros propios componentes, comenzando con experimentos neuronales entrenados desde parámetros aleatorios en Google Colab.

## Estado del proyecto

- **Fase actual:** prototipo de aprendizaje neuronal desde cero en Google Colab.
- **Motor experimental:** PyTorch; decoder Transformer causal tipo GPT con tokenizador BPE entrenado desde cero (BRAIN 0.2).
- **Datos:** corpus de ejemplo en español y textos propios aportados por el equipo, con permiso de uso.
- **Persistencia:** checkpoints y metadatos descargables desde Colab.
- **No requiere:** Ollama, llama.cpp ni Open WebUI para el experimento de entrenamiento.

Este prototipo no es todavía un asistente general ni un modelo comparable con Claude o ChatGPT. Su objetivo es validar el flujo de datos, tokenización, entrenamiento, generación y evaluación. La calidad dependerá de disponer de un corpus amplio, limpio y legal, además de capacidad de cómputo y pruebas rigurosas.

## Entrenar en Google Colab

Abre el cuaderno:

[**LANCELOT BRAIN 0.2 — GPT pequeño desde cero (recomendado)**](notebooks/LANCELOT_BRAIN_02_Colab.ipynb)

[**Abrir BRAIN 0.2 en Google Colab**](https://colab.research.google.com/github/HECTORWII22/Lancelot-IA/blob/main/notebooks/LANCELOT_BRAIN_02_Colab.ipynb)

[Experimento anterior de caracteres (BRAIN 0.1)](notebooks/LANCELOT_Colab_Test.ipynb)

Pasos:
1. Abre el cuaderno y selecciona GPU si está disponible.
2. Ejecuta las celdas en orden.
3. Amplía el corpus con textos propios y autorizados.
4. Entrena el modelo y revisa la pérdida de entrenamiento y validación.
5. Descarga el checkpoint generado y conserva una copia.

Consulta [la guía de entrenamiento](training/README.md) para conocer los límites y siguientes pasos.

## Dirección técnica

La arquitectura futura se organizará en componentes propios:

- **LANCELOT CORE:** coordinación del sistema.
- **LANCELOT ENGINE:** ejecución del modelo neuronal.
- **LANCELOT BRAIN:** arquitectura y razonamiento experimental.
- **LANCELOT TOKENIZER:** conversión de texto a tokens.
- **LANCELOT MEMORY:** memoria persistente, con controles de privacidad.
- **LANCELOT CHAT:** interfaz propia.
- **LANCELOT API:** integración con otras aplicaciones.

Estos nombres describen módulos planificados; no significa que todos estén implementados todavía.

## Plataformas

- **Google Colab:** entorno inicial de entrenamiento y experimentación.
- **Windows / Linux / macOS:** plataformas objetivo para desarrollo y ejecución futura.
- **Android / Termux:** plataforma objetivo posterior, sujeta a memoria y capacidad del dispositivo.

## Seguridad y datos

- No introduzcas datos personales, credenciales ni información privada en el corpus.
- Utiliza únicamente datos propios, de dominio público o con licencia que permita el uso previsto.
- Comprueba las licencias de los conjuntos de datos antes de entrenar o redistribuir modelos.
- No expongas servicios de desarrollo a Internet sin autenticación y medidas de seguridad.

## Licencia

La licencia del proyecto está pendiente de definición.