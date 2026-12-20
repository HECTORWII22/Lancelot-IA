# LANCELOT 2.0

**Local-first AI assistant for Android + Termux.**

LANCELOT 2.0 is being rebuilt as a modular project. The initial target is Android running Termux, with a local web GUI, an integrated terminal panel, persistent conversation storage, and an optional local GGUF inference engine.

## Design principles

- Local-first: no paid API or cloud account required for the core workflow.
- Modular: GUI, API server, memory, agent tools, and inference engine remain separate.
- Hardware-aware: detect device capabilities before recommending or downloading a model.
- Safe by default: agent tools are disabled until explicitly configured; terminal commands require user approval.
- Lightweight: start with a small Python server and add inference only after device diagnostics.

## Planned structure

```text
Lancelot-IA/
├── lancelot/           # Python application package
│   ├── core/
│   ├── engine/
│   ├── memory/
│   ├── server/
│   └── tools/
├── gui/                # Local browser interface
├── scripts/            # Termux setup, diagnostics, start/stop
├── tests/
├── config/
└── docs/
```

## Current status

This is the project foundation. No model is bundled, and no inference engine is installed automatically. Detect device capabilities before downloading GGUF files or compiling native code.

## Documentation

- [Termux setup](docs/TERMUX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Model selection](docs/MODELS.md)
- [Security](docs/SECURITY.md)

## License

License selection is pending. Third-party model files remain subject to their respective licenses.
