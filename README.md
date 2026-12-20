# LANCELOT 2.0

**Local-first, cross-platform AI assistant powered by Open WebUI.**

LANCELOT 2.0 targets **Windows, macOS, Linux, and Android**. Open WebUI is the primary user interface; LANCELOT provides the assistant identity, local API, memory, model routing, and permission-controlled tools.

## Platforms

- **Windows:** Open WebUI desktop app or self-hosted deployment.
- **macOS:** Open WebUI desktop app or self-hosted deployment.
- **Linux:** Open WebUI desktop app or self-hosted deployment.
- **Android:** access the Open WebUI instance through a mobile browser; a local Termux deployment is a separate, device-dependent experiment.

## Architecture

- **Interface:** Open WebUI; do not build a second chat UI unless a required feature cannot be provided through Open WebUI extensions or integrations.
- **LANCELOT API:** FastAPI service exposing an OpenAI-compatible API for Open WebUI.
- **Core:** assistant orchestration, personality, prompt assembly, and provider abstraction.
- **Inference:** optional llama.cpp server with user-selected GGUF models. Ollama is not required.
- **Memory:** SQLite for LANCELOT-specific state; Open WebUI retains its own user/chat data.
- **Tools:** allowlisted, permission-gated operations. Terminal execution remains disabled by default.

Open WebUI connects to OpenAI-compatible local servers. This lets LANCELOT use llama.cpp without requiring Ollama.

## Planned structure

```text
Lancelot-IA/
├── lancelot/           # Shared Python application package
│   ├── core/
│   ├── engine/
│   ├── memory/
│   ├── server/
│   └── tools/
├── docs/
├── scripts/
├── config/
├── tests/
└── docker-compose.yml  # Open WebUI service for desktop/server deployments
```

## Current status

The repository has the initial project foundation and Open WebUI integration plan. The LANCELOT API, inference integration, tool adapters, and platform packaging are not implemented yet. No model is bundled. Open WebUI is an external dependency and is not copied into this repository.

## Documentation

- [Open WebUI integration](docs/OPEN_WEBUI.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Termux setup](docs/TERMUX.md)
- [Model selection](docs/MODELS.md)
- [Security](docs/SECURITY.md)

## License

License selection is pending. Open WebUI and third-party models retain their own licenses.
