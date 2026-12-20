# Security model

- Bind the API to 127.0.0.1 by default.
- Do not expose the server to the LAN without explicit configuration and authentication.
- Keep terminal execution disabled by default.
- Require an explicit user approval for each command execution.
- Restrict file tools to a configured workspace directory.
- Reject path traversal and symlink escapes.
- Never execute model-generated shell commands automatically.
- Keep secrets out of logs, source control, and prompts.
- Treat imported documents and model output as untrusted input.
