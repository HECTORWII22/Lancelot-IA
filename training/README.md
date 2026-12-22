# LANCELOT — Guía de entrenamiento

## Cuaderno recomendado: BRAIN 0.2

Abre [LANCELOT BRAIN 0.2 en Google Colab](https://colab.research.google.com/github/HECTORWII22/Lancelot-IA/blob/main/notebooks/LANCELOT_BRAIN_02_Colab.ipynb).

Esta versión incluye:
- tokenizador BPE entrenado con el corpus aportado;
- decoder Transformer causal tipo GPT implementado en PyTorch;
- pesos inicializados aleatoriamente, sin cargar modelos preentrenados;
- entrada de archivos TXT y JSONL con conversaciones;
- separación de entrenamiento/validación, métricas y checkpoints.

Formato JSONL admitido por línea:

```json
{"text":"Un párrafo de conocimiento o documentación."}
{"messages":[{"role":"user","content":"¿Qué es Python?"},{"role":"assistant","content":"Python es un lenguaje de programación."}]}
```

Para conversación, usa ejemplos completos, diversos y correctos. El formato de los turnos debe ser consistente. Mantén documentos de validación fuera del entrenamiento y elimina duplicados entre conjuntos.

## Límites importantes

BRAIN 0.2 es un experimento pequeño de lenguaje, no un modelo comparable con Claude o ChatGPT. El código puede entrenar desde cero, pero eso no aporta automáticamente conocimiento ni razonamiento. Un corpus diminuto hará que el modelo memorice y genere texto pobre. Un descenso de pérdida no prueba que responda correctamente.

Alcanzar la calidad de modelos punteros requeriría una cantidad de datos, cómputo, investigación, evaluación y trabajo de seguridad fuera del alcance de una sesión normal de Colab. No afirmes equivalencia sin pruebas independientes.

## Reglas para los datos

1. Utiliza textos propios, de dominio público o con licencia compatible con entrenamiento y redistribución.
2. Conserva procedencia, licencia y fecha de cada fuente.
3. No introduzcas datos personales, credenciales ni información privada.
4. Elimina spam, duplicados y contenido de baja calidad.
5. Separa entrenamiento, validación y pruebas por documento o conversación.
6. Evalúa con preguntas no vistas y verifica los hechos externamente.

## Ruta técnica

1. BRAIN 0.1: Transformer de caracteres, solo como prueba de flujo.
2. BRAIN 0.2: tokenizador BPE y decoder causal GPT pequeño desde pesos aleatorios.
3. Aumentar y auditar el corpus; mejorar la evaluación y la reanudación.
4. Probar escalas mayores únicamente si hay datos y GPU suficientes.
5. Diseñar memoria, herramientas y seguridad como módulos separados del modelo.

Desarrollado por R.E.H.J Company para LANCELOT AI.
