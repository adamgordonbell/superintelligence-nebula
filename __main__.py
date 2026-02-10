"""Deploy GLM-4.7-Flash on AWS GPU instance with vLLM."""

import pulumi
import pulumi_aws as aws

# Configuration
config = pulumi.Config()
my_ip = config.get("myIp") or "44.237.17.56"

# Look up the Deep Learning Base OSS Nvidia Driver GPU AMI (Ubuntu 22.04)
ami = aws.ec2.get_ami(
    most_recent=True,
    owners=["amazon"],
    filters=[
        {
            "name": "name",
            "values": ["Deep Learning Base OSS Nvidia Driver GPU AMI (Ubuntu 22.04)*"],
        },
        {"name": "architecture", "values": ["x86_64"]},
        {"name": "state", "values": ["available"]},
    ],
)

# Security group allowing port 8000 from my IP only
security_group = aws.ec2.SecurityGroup(
    "vllm-sg",
    description="Allow vLLM API access from my IP",
    ingress=[
        {
            "protocol": "tcp",
            "from_port": 8000,
            "to_port": 8000,
            "cidr_blocks": [f"{my_ip}/32"],
            "description": "vLLM API",
        },
        {
            "protocol": "tcp",
            "from_port": 22,
            "to_port": 22,
            "cidr_blocks": [f"{my_ip}/32"],
            "description": "SSH access",
        },
    ],
    egress=[
        {
            "protocol": "-1",
            "from_port": 0,
            "to_port": 0,
            "cidr_blocks": ["0.0.0.0/0"],
            "description": "Allow all outbound",
        },
    ],
    tags={"Name": "vllm-glm-sg"},
)

# Read user data script
with open("user_data.sh", "r") as f:
    user_data = f.read()

# EC2 instance: g6e.xlarge with L40S 48GB
instance = aws.ec2.Instance(
    "glm-vllm-server",
    instance_type="g6e.xlarge",
    ami=ami.id,
    vpc_security_group_ids=[security_group.id],
    user_data=user_data,
    root_block_device={
        "volume_size": 500,
        "volume_type": "gp3",
        "delete_on_termination": True,
    },
    tags={"Name": "glm-4.7-flash-vllm"},
    associate_public_ip_address=True,
)

# Outputs
pulumi.export("instance_id", instance.id)
pulumi.export("public_ip", instance.public_ip)
pulumi.export("public_dns", instance.public_dns)
pulumi.export("vllm_endpoint", instance.public_ip.apply(lambda ip: f"http://{ip}:8000"))
pulumi.export("ami_id", ami.id)
pulumi.export("ami_name", ami.name)
