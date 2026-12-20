# LANCELOT 2.0 Architecture

## Platform targets

- Windows desktop
- macOS desktop
- Linux desktop
- Android browser client initially; Termux hosting is experimental and depends on device support

## Main components

1. **User interface: Open WebUI.** Use its supported desktop app or a self-hosted instance. Do not duplicate its chat UI.
2. **LANCELOT API: FastAPI.** Expose OpenAI-compatible `/v1/models` and `/v1/chat/completions` endpoints so Open WebUI can connect to LANCELOT as a provider.
3. **Core:** conversation orchestration, LANCELOT personality, prompt assembly, and provider abstraction.
4. **Memory:** SQLite for LANCELOT-specific long-term state. Open WebUI separately stores its users, chats, and settings.
5. **Inference:** optional llama.cpp server using a user-selected GGUF model. Ollama is not a required dependency.
6. **Tools:** allowlisted, permission-gated local operations. Terminal execution is off by default.

## Request flow

Open WebUI -> LANCELOT FastAPI API -> LANCELOT Core -> selected inference provider -> response streamed back to Open WebUI.

## OpenAI-compatible contract

Implement at minimum:
- `GET /v1/models`
- `POST /v1/chat/completions` with streaming support

Add tool/function calling only after the core permission model is implemented and tested. Embeddings can be added later if LANCELOT will provide its own RAG pipeline.

## Portability rules

- Keep assistant logic independent from the operating system and UI.
- Put filesystem, process, and hardware-specific operations behind platform adapters.
- Never assume paths, shell commands, CPU features, or package managers are identical across systems.
- Keep model selection separate from UI packaging: each device must pass its own hardware and compatibility checks.
- Build and test release artifacts on each target OS or a dedicated CI runner.

## Deployment strategy

- Windows/macOS/Linux: Open WebUI desktop app or a self-hosted Open WebUI deployment. The LANCELOT API and inference server run locally or on a trusted host.
- Android: connect through the mobile browser to an Open WebUI instance on the same device or a trusted LAN host. Running all services locally in Termux is experimental; validate device resources first.
- Docker Compose is provided as an optional Open WebUI deployment for machines with Docker. It is not required for the native desktop app.

## Security boundaries

- Bind LANCELOT API to loopback by default.
- If LAN access is enabled, require authentication and restrict trusted clients.
- Do not expose the Open WebUI or model API directly to the public internet.
- Never execute model-generated shell commands automatically.
- Require explicit approval and workspace restrictions for file/terminal tools.

## Startup sequence

1. Detect OS, architecture, memory, and available storage.
2. Load configuration and validate paths.
3. Initialize SQLite.
4. Start the inference provider only when configured and compatible.
5. Start the LANCELOT API.
6. Start/connect Open WebUI.
7. Report UI, API, and model readiness separately.

## Resource policy

Do not infer model compatibility from RAM alone. Consider available memory, CPU/ABI, storage, thermal constraints, context length, and measured performance. Open WebUI is the interface; model inference still consumes device resources separately.
