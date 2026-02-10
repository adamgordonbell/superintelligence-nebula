#!/bin/bash
set -ex

# Log everything to a file for debugging
exec > >(tee /var/log/user-data.log) 2>&1

echo "Starting vLLM setup for GLM-4.7-Flash..."

# Wait for cloud-init to complete
cloud-init status --wait

# Update system
apt-get update -y

# Install pip if not present
apt-get install -y python3-pip

# Install vLLM nightly build
pip install -U vllm --pre --index-url https://pypi.org/simple --extra-index-url https://wheels.vllm.ai/nightly

# Install transformers from git (required for GLM-4.7)
pip install git+https://github.com/huggingface/transformers.git

# Create systemd service for vLLM
cat > /etc/systemd/system/vllm.service << 'EOF'
[Unit]
Description=vLLM Server for GLM-4.7-Flash
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root
ExecStart=/usr/local/bin/vllm serve zai-org/GLM-4.7-Flash \
    --tensor-parallel-size 1 \
    --trust-remote-code \
    --tool-call-parser glm47 \
    --reasoning-parser glm45 \
    --enable-auto-tool-choice \
    --served-model-name glm-4.7-flash \
    --port 8000
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Enable and start the service
systemctl daemon-reload
systemctl enable vllm.service
systemctl start vllm.service

echo "vLLM setup complete. Service starting..."
