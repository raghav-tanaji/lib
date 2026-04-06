from huggingface_hub import snapshot_download



# Local directory where you want to download the model
local_dir = "/Users/raghav.tanaji/Desktop/gitrepos/lib/Models/llama4_scout_17b"

# Model ID on Hugging Face
model_id = "meta-llama/Llama-4-Scout-17B-16E-Instruct"

# Download the model snapshot
snapshot_download(
    repo_id=model_id,
    local_dir=local_dir,
    local_dir_use_symlinks=False,  # Set to False to avoid symlink issues
    max_workers=16,                # use more threads to speed up
    resume_download=True,
)

print(f"✅ Model downloaded to: {local_dir}")