# HF to S3 - Fast Hugging Face Model Transfer

Optimized script to download models from Hugging Face and upload them to S3 with maximum speed.

## 🚀 Quick Start

```bash
# Set your HF token (required for gated models)
export HF_TOKEN="your_token_here"

# Basic usage (8 parallel workers)
./hf_to_s3.sh openai/gpt-oss-120b

# Faster: 16 parallel workers
./hf_to_s3.sh openai/gpt-oss-120b 16

# Ultra-fast: 32 workers + hf_transfer (5-10x faster!)
./hf_to_s3.sh openai/gpt-oss-120b 32 true
```

## ⚡ Performance Optimizations

### 1. Parallel Downloads (Default: 8 workers)
The script uses `max_workers` parameter to download multiple files simultaneously:
- **Small models (<10GB)**: 8 workers is sufficient
- **Medium models (10-50GB)**: Use 16 workers
- **Large models (>50GB)**: Use 32 workers

```bash
./hf_to_s3.sh meta-llama/Llama-3-70b 32
```

### 2. HF Transfer (Optional - 5-10x faster!)
For very large models, install `hf_transfer` for rust-based ultra-fast downloads:

```bash
# One-time installation
pip install hf_transfer

# Use it
./hf_to_s3.sh meta-llama/Llama-3-70b 32 true
```

**Benchmark**: Llama-3-70B download time:
- Without hf_transfer: ~45 minutes
- With hf_transfer: ~5-8 minutes

### 3. Resume Capability
If download is interrupted, simply re-run the same command. The script automatically resumes from where it left off.

### 4. Optimized S3 Upload
The script configures AWS CLI for parallel S3 uploads:
- 20 concurrent requests
- 64MB multipart threshold
- 16MB chunk size

## 📋 Requirements

```bash
# Required
pip install -U "huggingface_hub[cli]" awscli

# Optional (for ultra-fast downloads)
pip install hf_transfer
```

## 🔧 Advanced Usage

### Skip Unnecessary Files
Edit the script to uncomment `ignore_patterns` to skip README, text files, etc:

```python
snapshot_download(
    repo_id='$MODEL_ID',
    local_dir='$LOCAL_DIR',
    max_workers=$MAX_WORKERS,
    ignore_patterns=["*.md", "*.txt", ".gitattributes"],  # Uncomment this line
)
```

### Download Specific Files Only
Use `allow_patterns` to download only specific file types:

```python
snapshot_download(
    repo_id='$MODEL_ID',
    local_dir='$LOCAL_DIR',
    max_workers=$MAX_WORKERS,
    allow_patterns=["*.safetensors", "*.json"],  # Only download these
)
```

## 📊 Expected Download Times

| Model Size | Workers | HF Transfer | Time |
|------------|---------|-------------|------|
| 7B params  | 8       | No          | 5-10 min |
| 7B params  | 16      | Yes         | 1-2 min |
| 70B params | 8       | No          | 45-60 min |
| 70B params | 32      | Yes         | 5-8 min |
| 405B params| 32      | Yes         | 20-30 min |

*Times vary based on network speed and HF server load*

## 🛡️ Error Handling

- **Authentication errors**: Ensure `HF_TOKEN` is set
- **Network interruptions**: Re-run the same command (auto-resumes)
- **S3 upload fails**: Check AWS credentials and S3 bucket permissions
- **Disk space**: Script cleans up local files after successful S3 upload

## 🎯 Target S3 Bucket

Default: `s3://sf0-data-connector-aws-dev4/models/`

To change, edit the `S3_URI` variable in the script:
```bash
S3_URI="s3://your-bucket-name/your-path/$MODEL_NAME/"
```

## 📝 Example Workflow

```bash
# 1. Set authentication
export HF_TOKEN="hf_your_token_here"

# 2. One-time setup for ultra-fast downloads
pip install hf_transfer

# 3. Download large model with maximum speed
./hf_to_s3.sh meta-llama/Llama-3-70b 32 true

# Output:
# ✓ hf_transfer enabled - expect 5-10x faster downloads!
# Downloading with 32 parallel workers...
# ✓ Download complete!
# Syncing files to S3 (parallel upload)...
# ✓ Local files deleted to save space
# ✅ Success! Llama-3-70b is in S3
```

## 🐛 Troubleshooting

**hf_transfer not working?**
```bash
# Verify installation
python3 -c "import hf_transfer; print('OK')"

# Reinstall if needed
pip uninstall hf_transfer && pip install hf_transfer
```

**Slow downloads despite settings?**
- Check HF server status: https://status.huggingface.co/
- Try different worker counts: 8, 16, 24, 32
- Verify network speed: `speedtest-cli`

**S3 upload slow?**
- Check AWS region latency
- Verify IAM permissions for S3 bucket
- Increase `max_concurrent_requests` in script (currently: 20)
