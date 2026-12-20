# Open WebUI integration

Open WebUI is the official LANCELOT 2.0 interface. LANCELOT remains the assistant backend and model orchestration layer.

## Recommended arrangement

- Install Open WebUI using its official desktop app on Windows, macOS, or Linux, or deploy it with Docker/Python.
- Run the LANCELOT API as a separate local service.
- Configure Open WebUI to connect to LANCELOT using an OpenAI-compatible Chat Completions connection.
- LANCELOT can route requests to a local llama.cpp server. Ollama is not required.

## Connect Open WebUI to LANCELOT

When the LANCELOT API is implemented and running:

1. Open Open WebUI and sign in as an administrator.
2. Open **Settings → Connections**.
3. Add **OpenAI-Compatible (Chat Completions)**.
4. Set the URL to `http://127.0.0.1:8765/v1` (adjust the port if the LANCELOT API configuration changes).
5. Configure the API key required by the LANCELOT API.
6. Save and select a model exposed by `GET /v1/models`.

The LANCELOT API must implement:
- `GET /v1/models`
- `POST /v1/chat/completions`, including server-sent event streaming for streamed responses.

## Connect llama.cpp directly (development fallback)

For an initial prototype, Open WebUI can connect directly to a llama.cpp server. Start llama.cpp with a GGUF model and configure an OpenAI-compatible connection using its `/v1` endpoint. This is useful for testing inference before the LANCELOT API is ready, but it bypasses LANCELOT's personality, memory, and tool policies.

## Desktop and Android use

- Windows, macOS, and Linux: use the official Open WebUI desktop application or a self-hosted instance.
- Android: use the mobile browser to access an Open WebUI instance. Hosting the full stack inside Termux is not promised until tested on the actual phone.
- Docker Compose is an optional self-hosted route for systems with Docker installed.

## Important distinction

Open WebUI supplies the chat interface, conversation experience, and its own integrations. It is not itself the LANCELOT inference engine. LANCELOT must provide the API and safety-controlled tools. A privileged terminal panel is not enabled merely by installing Open WebUI; any such capability must be added deliberately and secured.

## Official references

- Open WebUI quick start: https://docs.openwebui.com/getting-started/quick-start/
- OpenAI-compatible connections: https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible/
- llama.cpp connection: https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-llama-cpp/
