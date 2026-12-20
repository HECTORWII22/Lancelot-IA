# Termux setup

## Status

This is the planned installation guide. The bootstrap script is intentionally diagnostic-only until the target device has been measured.

## Prepare Termux

Use a current Termux build from a trusted distribution source. Then run:

```sh
pkg update && pkg upgrade
pkg install python git clang cmake make
```

Do not run commands as root and do not grant storage access unless a feature needs it.

## Diagnose first

Run:

```sh
bash scripts/diagnose.sh
```

Share the output before selecting a model or compiling llama.cpp.

## Next steps

After diagnostics, choose a compatible llama.cpp build strategy and a GGUF model. Keep model files outside Git; they are large and have separate licenses.
