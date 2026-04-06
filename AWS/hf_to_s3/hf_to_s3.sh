#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Default values for faster downloads
MAX_WORKERS=8  # Parallel download workers
USE_HF_TRANSFER=false  # Ultra-fast download for large models

# Check if the user provided a model ID
if [ -z "$1" ]; then
    echo "Error: No model ID provided."
    echo "Usage: ./hf_to_s3.sh <huggingface-repo-id> [max_workers] [use_hf_transfer]"
    echo ""
    echo "Examples:"
    echo "  ./hf_to_s3.sh openai/gpt-oss-20b"
    echo "  ./hf_to_s3.sh openai/gpt-oss-20b 16              # Use 16 parallel workers"
    echo "  ./hf_to_s3.sh openai/gpt-oss-20b 16 true         # Use hf_transfer for ultra-fast download"
    echo ""
    echo "Performance Tips:"
    echo "  - For faster downloads, increase max_workers (default: 8, recommend: 16-32)"
    echo "  - For very large models (>100GB), install hf_transfer: pip install hf_transfer"
    echo "  - Ensure HF_TOKEN is set: export HF_TOKEN='your_token_here'"
    exit 1
fi

MODEL_ID=$1
MODEL_NAME="${MODEL_ID##*/}"

# Override defaults if provided
if [ -n "$2" ]; then
    MAX_WORKERS=$2
fi

if [ "$3" = "true" ] || [ "$3" = "1" ]; then
    USE_HF_TRANSFER=true
fi

LOCAL_DIR="./$MODEL_NAME"
S3_URI="s3://sf0-data-connector-aws-dev4/models/$MODEL_NAME/"

echo "====================================================="
echo " Starting FAST download for: $MODEL_ID"
echo " Local Directory: $LOCAL_DIR"
echo " Target S3 URI: $S3_URI"
echo " Max Workers: $MAX_WORKERS"
echo " HF Transfer: $USE_HF_TRANSFER"
echo "====================================================="

# Check if HF_TOKEN is set
if [ -z "$HF_TOKEN" ]; then
    echo "⚠️  Warning: HF_TOKEN not set. Some models may require authentication."
    echo "   Set it with: export HF_TOKEN='your_token_here'"
fi

# Install hf_transfer if requested and not already installed
if [ "$USE_HF_TRANSFER" = true ]; then
    echo -e "\n---> Checking hf_transfer installation..."
    python3 -c "import hf_transfer" 2>/dev/null || {
        echo "Installing hf_transfer for ultra-fast downloads..."
        pip3 install -q hf_transfer
    }
fi

# 1. Download using Python with optimizations
echo -e "\n---> [1/3] Downloading model from Hugging Face (optimized)..."

# Convert bash boolean to Python boolean
if [ "$USE_HF_TRANSFER" = true ]; then
    PYTHON_USE_HF_TRANSFER="True"
else
    PYTHON_USE_HF_TRANSFER="False"
fi

python3 << EOF
import sys
import os
from huggingface_hub import snapshot_download

# Enable hf_transfer if requested (can be 10x faster for large models)
if $PYTHON_USE_HF_TRANSFER:
    os.environ['HF_HUB_ENABLE_HF_TRANSFER'] = '1'
    print("✓ hf_transfer enabled - expect 5-10x faster downloads!")

try:
    print(f"Downloading with $MAX_WORKERS parallel workers...")

    # Download with optimizations
    snapshot_download(
        repo_id='$MODEL_ID',
        local_dir='$LOCAL_DIR',
        max_workers=$MAX_WORKERS,  # Parallel downloads
        resume_download=True,       # Resume if interrupted
        # Uncomment below to skip unnecessary files:
        # ignore_patterns=["*.md", "*.txt", ".gitattributes"],
    )
    print("\n✓ Download complete!")
except Exception as e:
    print(f'❌ Error downloading model: {e}')
    sys.exit(1)
EOF

# 2. Upload to S3 using AWS CLI with parallel uploads
echo -e "\n---> [2/3] Syncing files to S3 (parallel upload)..."
# Use multiple processes for faster S3 upload
aws configure set default.s3.max_concurrent_requests 20
aws configure set default.s3.multipart_threshold 64MB
aws configure set default.s3.multipart_chunksize 16MB

aws s3 sync "$LOCAL_DIR" "$S3_URI" --no-progress

# 3. Clean up the local drive
echo -e "\n---> [3/3] Deleting local folder ($LOCAL_DIR) after successful upload..."
rm -rf "$LOCAL_DIR"

echo -e "\n====================================================="
echo " ✅ Success! $MODEL_NAME is in S3"
echo " 📍 Location: $S3_URI"
echo " 🗑️  Local files deleted to save space"
echo "====================================================="
echo ""
echo "Performance Tips for Next Time:"
echo "  • Use more workers: ./hf_to_s3.sh $MODEL_ID 32"
echo "  • For huge models: pip install hf_transfer && ./hf_to_s3.sh $MODEL_ID 32 true"
