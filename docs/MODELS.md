# Local model selection

No default model is selected yet.

## Selection criteria

- Android ABI and CPU capabilities
- Total and available RAM
- Storage available for model plus runtime files
- Quantization and context length
- License and redistribution terms
- Actual token generation speed and thermal behavior

## Initial benchmark policy

Start with a small instruct model in GGUF, typically a 1B–3B class candidate only if device measurements support it. Prefer a 4-bit quantization such as Q4_K_M when available, but compare actual memory use. Begin with a 1K–2K context and increase only after stable tests.

RAM bands are rough screening guidance, not guarantees. A model's file size is not its complete runtime memory requirement. Do not download a model until device diagnostics are reviewed.
