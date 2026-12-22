# LANCELOT — Guía de entrenamiento

## Objetivo de la fase inicial

Construir un prototipo de modelo de lenguaje pequeño desde parámetros aleatorios. La primera prueba usa un Transformer causal a nivel de caracteres en PyTorch.

## Qué demuestra

- Preparación de un corpus de texto.
- Creación de un vocabulario/tokenizador sencillo.
- Entrenamiento autoregresivo para predecir el siguiente carácter.
- Seguimiento de pérdida de entrenamiento y validación.
- Generación de texto y guardado de checkpoints.

## Qué NO demuestra

El prototipo no tiene comprensión semántica fiable, razonamiento general, memoria conversacional persistente ni conocimientos comparables a un asistente moderno. Un corpus diminuto puede provocar memorización y texto incoherente. Una pérdida menor tampoco garantiza respuestas correctas.

## Datos recomendados

1. Priorizar textos en español de calidad y con licencias verificadas.
2. Mantener procedencia, licencia y fecha de cada fuente.
3. Eliminar duplicados, spam, datos personales y credenciales.
4. Separar entrenamiento, validación y pruebas.
5. No evaluar el modelo únicamente con ejemplos que ya vio.

## Ruta de desarrollo

1. Mini Transformer de caracteres (prueba actual).
2. Tokenizador subword y corpus curado.
3. Entrenamiento reproducible, checkpoints reanudables y métricas.
4. Evaluaciones de conocimiento, seguridad y calidad.
5. Arquitectura ampliada solo cuando los resultados y recursos lo justifiquen.

## Requisitos

Google Colab con Python y PyTorch. Una GPU acelera el experimento, pero el cuaderno también puede ejecutarse en CPU con más tiempo.

Desarrollado por R.E.H.J Company para LANCELOT AI.