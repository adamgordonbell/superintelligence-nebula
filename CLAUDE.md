# Superintelligence Nebula

## Project Overview

Simple Pulumi project to deploy GLM-4.7-Flash on a single AWS GPU instance.

## Stack

- **Language:** Python
- **Cloud:** AWS (us-west-2)
- **Instance:** g6e.xlarge (L40S 48GB VRAM)
- **Model:** GLM-4.7-Flash (30B MoE, ~3B active) via `zai-org/GLM-4.7-Flash`
- **Server:** vLLM nightly (OpenAI-compatible, with GLM tool calling support)

## Key Files

- `__main__.py` - Pulumi infrastructure code
- `user_data.sh` - EC2 bootstrap script (installs drivers, starts vLLM)
- `requirements.txt` - Python dependencies
- `tools.py` - Email/calendar tools for `llm` CLI demos

## Design Decisions

1. **EC2 not EKS** - Simplicity for demo purposes
2. **us-west-2** - G6e availability (not available in ca-central-1)
3. **GLM-4.7-Flash** - 30B MoE fits comfortably on 48GB; strong tool calling
4. **vLLM nightly** - Required for GLM-4.7 support + tool call parser (`--tool-call-parser glm47`)
5. **`--trust-remote-code`** - Required for GLM architecture

## Demo Flow

1. Show the Pulumi code
2. `pulumi up`
3. Wait for vLLM to load (~5 min)
4. Use `llm` CLI with tools to demo agentic behavior
