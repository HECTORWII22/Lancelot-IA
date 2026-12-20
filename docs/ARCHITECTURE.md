# LANCELOT 2.0 Architecture

## Platform targets

- Windows desktop
- macOS desktop
- Linux desktop
- Android (Termux first; native packaging evaluated separately)

## Shared runtime layers

1. **GUI**: shared web frontend. Desktop builds may package it with Tauri; Android can initially use a local browser interface.
2. **API server**: FastAPI endpoints and WebSocket streaming on loopback by default.
3. **Core**: conversation orchestration, prompt assembly, and provider abstraction.
4. **Memory**: SQLite persistence for conversations and messages.
5. **Inference engine**: optional llama.cpp backend using a user-selected GGUF model. Native builds and optimizations are platform-specific.
6. **Tools**: allowlisted, permission-gated local operations with OS-aware implementations.

## Portability rules

- Keep assistant logic independent from the operating system and GUI.
- Put filesystem, process, and hardware-specific operations behind platform adapters.
- Never assume paths, shell commands, CPU features, or package managers are identical across systems.
- Keep model selection separate from UI packaging: each device must pass its own hardware and compatibility checks.
- Build and test release artifacts on each target OS or a dedicated CI runner.

## Desktop packaging

Tauri is the planned desktop wrapper for Windows, macOS, and Linux. The same frontend should be reused across desktop targets. Native permissions must be explicitly scoped. This is a plan, not an implemented integration yet.

## Android

Start with Termux to validate the Python core and local inference workflow. Android-specific packaging, lifecycle handling, storage permissions, and native integration will be handled separately after the core stabilizes.

## Runtime boundaries

The core must not depend directly on llama.cpp. Define a provider interface so a future engine can be substituted without rewriting chat logic. The server must not expose a public network listener by default. GUI requests use localhost.

## Startup sequence

1. Detect OS, architecture, memory, and available storage.
2. Load configuration and validate paths.
3. Initialize SQLite.
4. Start API and GUI.
5. Start inference only when a compatible engine and model have been configured.
6. Report model readiness separately from GUI/server readiness.

## Resource policy

Do not infer model compatibility from RAM alone. Consider available memory, ABI/CPU architecture, storage, thermal constraints, context length, and measured performance. Start with a small context and benchmark before increasing it.
