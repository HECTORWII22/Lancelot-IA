# LANCELOT 2.0 Architecture

## Runtime layers

1. **GUI**: browser-based local interface served by the application. Chat and terminal are separate panels.
2. **API server**: FastAPI endpoints and WebSocket streaming on loopback only by default.
3. **Core**: conversation orchestration, prompt assembly, and provider abstraction.
4. **Memory**: SQLite persistence for conversations and messages.
5. **Inference engine**: optional llama.cpp process using a user-selected GGUF model.
6. **Tools**: allowlisted, permission-gated local operations.

## Boundaries

The core must not depend directly on llama.cpp. Define a provider interface so a future engine can be substituted without rewriting chat logic. The server must not expose a public network listener by default. GUI requests use localhost.

## Startup sequence

1. Run read-only device diagnostics.
2. Load configuration and validate paths.
3. Initialize SQLite.
4. Start API and GUI.
5. Start inference only when a compatible model has been configured.
6. Report model readiness separately from GUI/server readiness.

## Resource policy

Do not infer model compatibility from RAM alone. Consider available memory, ABI/CPU architecture, storage, thermal constraints, context length, and measured performance. Start with a small context and benchmark before increasing it.
