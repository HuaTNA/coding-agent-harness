# Coding Agent Harness

A deliberately small, single-agent coding harness written in Python. It gives a language model
three tools (`read_file`, `write_file`, and `run_command`), runs the model/tool loop, and can ask
the agent to repair a task until a pytest verification command passes.

The first working provider is local [Ollama](https://ollama.com/). Provider stubs make the boundary
for OpenAI and Anthropic/Claude explicit without requiring paid API credentials in version 0.1.

## Architecture

```text
task -> agent loop -> LLM provider -> tool call
              ^                       |
              |---- tool result <-----|
              |
              +---- pytest verification -> repair attempt (when needed)
```

All file tools are restricted to the selected workspace. `run_command` always starts there and has
a configurable timeout. This is a learning project, not a hardened sandbox; only run it on code and
commands you trust.

## Quick start

Requirements: Python 3.11+ and Ollama.

```bash
ollama pull qwen2.5-coder:7b
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'

# Run one coding task and verify it with pytest
coding-agent "Fix the failing tests" --workspace ./example-project

# Skip the verification/repair loop
coding-agent "Explain this codebase" --workspace . --no-verify
```

Defaults can be changed with flags or environment variables:

```bash
OLLAMA_MODEL=qwen2.5-coder:7b OLLAMA_HOST=http://localhost:11434 coding-agent "Add tests"
```

Useful options:

```text
--model MODEL             Ollama model name
--verify-command COMMAND  Verification command (default: pytest -q)
--max-steps N             Maximum model turns per agent run
--max-repairs N           Maximum repair attempts after failed verification
```

## Adding another provider

Implement `LLMProvider.chat(messages, tools)` in `providers/base.py`, returning an
`AssistantMessage`. `OpenAIProvider` and `ClaudeProvider` currently fail with an intentional,
actionable message; they are placeholders for future API implementations.

## Development

```bash
python -m pytest -q
ruff check .
```

## Scope

Version 0.1 intentionally has one agent, three tools, one local provider, bounded loops, and pytest
verification. Multi-agent orchestration, permission prompts, streaming, and production sandboxing
are out of scope.

