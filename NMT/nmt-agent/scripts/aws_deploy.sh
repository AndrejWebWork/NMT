#!/bin/bash
# AWS EC2 Free Tier Deployment Script

echo "Deploying to AWS EC2 Free Tier (t2.micro)"

# Update system
sudo apt-get update
sudo apt-get install -y python3-pip git

# Clone repository
git clone https://github.com/yourusername/nmt-agent.git
cd nmt-agent

# Install dependencies
pip3 install -r requirements.txt

# Download models
python3 scripts/download_models.py

# Start API server
nohup python3 src/deployment/api_server.py > api.log 2>&1 &

echo "Deployment complete! API running on port 8000"
echo "Cost: $0.00 (Free Tier)"
