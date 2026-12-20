# LANCELOT 2.0

**Local-first, cross-platform AI assistant.**

LANCELOT 2.0 is designed for **Windows, macOS, Linux, and Android**. The goal is one shared assistant core with a consistent GUI, integrated terminal panel, persistent conversations, and an optional local GGUF inference engine.

## Platforms

- **Windows:** desktop application.
- **macOS:** desktop application.
- **Linux:** desktop application.
- **Android:** app or Termux-based runtime, depending on device support.

## Design principles

- Local-first: no paid API or cloud account required for the core workflow.
- Shared core: reuse assistant logic, memory, and inference interfaces across platforms.
- Native packaging: provide installers/packages appropriate to each operating system.
- Hardware-aware: detect device capabilities before recommending or downloading a model.
- Safe by default: tools are disabled until configured; terminal commands require user approval.
- Modular: GUI, API, memory, tools, and inference engine remain separate.

## Planned architecture

- **Core:** Python application logic and provider interface.
- **Inference:** optional llama.cpp backend with user-selected GGUF models; platform-specific builds may be needed.
- **Memory:** SQLite.
- **API:** FastAPI/WebSocket for the local service where applicable.
- **Desktop GUI:** shared web frontend packaged as a desktop app with Tauri.
- **Android:** Termux runtime initially; evaluate a native Android wrapper as a separate packaging target.

Tauri is a candidate for cross-platform packaging, not a completed integration yet.

## Planned structure

```text
Lancelot-IA/
├── lancelot/           # Shared Python application package
│   ├── core/
│   ├── engine/
│   ├── memory/
│   ├── server/
│   └── tools/
├── gui/                # Shared frontend
├── desktop/            # Tauri desktop wrapper (planned)
├── android/            # Android packaging/integration (planned)
├── scripts/            # Setup, diagnostics, build helpers
├── tests/
├── config/
└── docs/
```

## Current status

The repository contains the initial project foundation and documentation. Native desktop/mobile packaging, the GUI, and inference integration are not implemented yet. No model is bundled. Test each target separately before claiming a release is supported.

## Documentation

- [Termux setup](docs/TERMUX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Model selection](docs/MODELS.md)
- [Security](docs/SECURITY.md)

## License

License selection is pending. Third-party model files remain subject to their respective licenses.
