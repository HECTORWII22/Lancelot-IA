# LANCELOT 2.0

**Asistente de inteligencia artificial local y multiplataforma, desarrollado por R.E.H.J Company.**

LANCELOT 2.0 está diseñado para Windows, macOS, Linux y Android. Open WebUI es la interfaz de conversación prevista; LANCELOT proporciona identidad, API, orquestación y controles de seguridad.

## Estado actual

Ya existe una primera base funcional del backend:

- API FastAPI con endpoints `/health`, `/v1/models` y `/v1/chat/completions`.
- Compatibilidad inicial con el protocolo OpenAI para conectar Open WebUI.
- Adaptador HTTP para un servidor local `llama.cpp`.
- Respuestas normales y retransmisión de streaming SSE.
- Identidad y prompt base de LANCELOT.
- Clave API opcional mediante variable de entorno.
- Ejecución local limitada a loopback por defecto.

**Importante:** esta es la primera base del backend. Aún no incluye memoria persistente, herramientas, interfaz propia ni instaladores multiplataforma. No se incluye ningún modelo GGUF.

## Requisitos

- Python 3.10 o posterior.
- Un servidor `llama.cpp` compatible con la API OpenAI, si se desea inferencia local.
- Un modelo GGUF compatible, descargado por el usuario y respetando su licencia.

Ollama no es necesario.

## Inicio rápido del backend

### 1. Crear un entorno virtual

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Configurar llama.cpp

Inicia `llama-server` con un modelo GGUF compatible. Ejemplo:

```bash
llama-server -m /ruta/al/modelo.gguf --host 127.0.0.1 --port 8080
```

En Windows, sustituye la ruta por la ubicación real del archivo GGUF. No descargues un modelo sin comprobar antes la memoria disponible, arquitectura, almacenamiento y licencia.

### 3. Iniciar LANCELOT

```bash
python run.py
```

La API queda disponible en `http://127.0.0.1:8765`.

Comprobaciones:

- `http://127.0.0.1:8765/health`
- `http://127.0.0.1:8765/docs`
- `http://127.0.0.1:8765/v1/models`

### 4. Conectar Open WebUI

Configura una conexión OpenAI-compatible con:

- URL: `http://127.0.0.1:8765/v1`
- API key: la configurada en `LANCELOT_API_KEY`, si se habilitó.

Si no se configura una clave, conserva el servicio en loopback; no lo expongas a la red.

## Configuración

Variables disponibles:

| Variable | Valor predeterminado | Función |
|---|---|---|
| `LANCELOT_HOST` | `127.0.0.1` | Interfaz de escucha |
| `LANCELOT_PORT` | `8765` | Puerto de la API |
| `LANCELOT_LLAMA_URL` | `http://127.0.0.1:8080/v1` | URL de llama.cpp |
| `LANCELOT_UPSTREAM_MODEL` | `gpt-3.5-turbo` | Identificador enviado al motor |
| `LANCELOT_MODEL_NAME` | `lancelot-local` | Nombre visible para el cliente |
| `LANCELOT_API_KEY` | sin configurar | Clave opcional de autenticación |

Consulta `.env.example` como referencia. El archivo real `.env` no debe subirse a Git.

## Plataformas

- **Windows, macOS y Linux:** el backend puede ejecutarse localmente; Open WebUI puede usarse como interfaz.
- **Android:** el acceso desde navegador a un servidor de confianza es el primer objetivo. Ejecutar todo dentro de Termux sigue siendo experimental y depende del hardware real del teléfono.

## Seguridad

- El backend escucha en loopback por defecto.
- No publiques la API ni llama.cpp directamente en Internet.
- Si habilitas acceso LAN, configura una clave larga y controles de red.
- La ejecución de terminal y el acceso a archivos no están implementados ni habilitados.
- No se ejecutan comandos generados por el modelo.

## Documentación

- [Arquitectura](docs/ARCHITECTURE.md)
- [API y ejecución](docs/API.md)
- [Integración con Open WebUI](docs/OPEN_WEBUI.md)
- [Modelos](docs/MODELS.md)
- [Termux](docs/TERMUX.md)
- [Seguridad](docs/SECURITY.md)

## Licencia

La selección de licencia del proyecto está pendiente. Open WebUI, llama.cpp y cada modelo de terceros conservan sus respectivas licencias.
