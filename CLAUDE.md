# Superintelligence Nebula

## Project Overview

Simple Pulumi project to deploy Qwen3-Coder-Next on a single AWS GPU instance.

## Stack

- **Language:** Python
- **Cloud:** AWS (us-west-2)
- **Instance:** g6e.xlarge (L40S 48GB VRAM)
- **Model:** Qwen3-Coder-Next (INT4 quantization)
- **Server:** vLLM (OpenAI-compatible)

## Key Files

- `__main__.py` - Pulumi infrastructure code
- `user_data.sh` - EC2 bootstrap script (installs drivers, starts vLLM)
- `requirements.txt` - Python dependencies

## Design Decisions

1. **EC2 not EKS** - Simplicity for demo purposes
2. **us-west-2** - G6e availability (not available in ca-central-1)
3. **INT4 quantization** - Fits in 48GB with room for KV cache
4. **vLLM** - Best OpenAI-compatible server with tool calling support

## Demo Flow

1. Show the Pulumi code
2. `pulumi up`
3. Wait for vLLM to load (~5 min)
4. Use `llm` CLI with tools to demo agentic behavior
