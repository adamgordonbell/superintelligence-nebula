# Superintelligence Nebula

Deploy Qwen3-Coder-Next on AWS with Pulumi.

Part of the [Superintelligence Infrastructure](https://www.pulumi.com/product/superintelligence-infrastructure/) demo series.

## What This Does

Provisions a GPU instance on AWS running vLLM with Qwen3-Coder-Next, exposing an OpenAI-compatible API endpoint.

## Prerequisites

- AWS credentials configured
- Pulumi CLI installed
- Python 3.10+

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Configure
pulumi config set aws:region us-west-2

# Deploy
pulumi up

# Get the endpoint
pulumi stack output endpoint
```

## Architecture

```
EC2 instance (g6e.xlarge - L40S 48GB)
  └── NVIDIA GPU drivers
       └── Docker + vLLM container
            └── Qwen3-Coder-Next (INT4)
                 └── OpenAI-compatible API :8000
```

## Using the Endpoint

With Simon Willison's `llm` CLI:

```bash
llm -m qwen "Write a Python function to parse JSON"
```

Or via curl:

```bash
curl http://<endpoint>:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "Qwen/Qwen3-Coder-Next", "messages": [{"role": "user", "content": "Hello"}]}'
```

## Cost

~$1.50/hour for g6e.xlarge on-demand. Remember to `pulumi destroy` when done.

## Series

- **nebula** (this one) - Qwen3-Coder-Next on EC2
- quasar - coming soon
- pulsar - coming soon
