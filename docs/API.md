# LANCELOT API — guía inicial

## Requisitos

- Python 3.10 o posterior.
- Dependencias de `requirements.txt`.
- Un servidor `llama.cpp` con API compatible con OpenAI para generar respuestas.

## Arranque

1. Crea y activa un entorno virtual.
2. Instala dependencias con `python -m pip install -r requirements.txt`.
3. Inicia `llama-server` en `127.0.0.1:8080` con un GGUF compatible.
4. Ejecuta `python run.py`.
5. Comprueba `http://127.0.0.1:8765/health`.

## Variables de entorno

- `LANCELOT_HOST`: host de escucha; por defecto `127.0.0.1`.
- `LANCELOT_PORT`: puerto; por defecto `8765`.
- `LANCELOT_LLAMA_URL`: URL base del servidor llama.cpp; por defecto `http://127.0.0.1:8080/v1`.
- `LANCELOT_UPSTREAM_MODEL`: nombre de modelo enviado al motor llama.cpp.
- `LANCELOT_MODEL_NAME`: nombre público mostrado a Open WebUI.
- `LANCELOT_API_KEY`: clave opcional. Si se define, las peticiones deben enviar `Authorization: Bearer <clave>` o `X-API-Key: <clave>`.

## Endpoints

### GET /health

Devuelve el estado del servicio y si el servidor llama.cpp responde.

### GET /v1/models

Devuelve el modelo público configurado para LANCELOT.

### POST /v1/chat/completions

Acepta el formato de Chat Completions de OpenAI. Admite `stream: true` para retransmitir eventos SSE del servidor llama.cpp.

Ejemplo:

```json
{
  "model": "lancelot-local",
  "messages": [
    {"role": "user", "content": "Hola, LANCELOT"}
  ],
  "stream": false
}
```

El backend inserta el prompt de identidad de LANCELOT antes de los mensajes del cliente.

## Conexión con Open WebUI

Agrega una conexión OpenAI-compatible con URL base `http://127.0.0.1:8765/v1`. Usa la clave API configurada, si existe.

## Límites de esta versión

- No hay memoria persistente propia todavía.
- No hay ejecución de comandos ni herramientas de archivos.
- No hay selección automática ni descarga de modelos.
- No se debe exponer la API a Internet.
- Android/Termux requiere pruebas en el dispositivo real.
