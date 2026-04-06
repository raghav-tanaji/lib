import os
import argparse
from huggingface_hub import snapshot_download
from urllib.parse import urlparse

# No default token - must be provided via environment or CLI
DEFAULT_HF_TOKEN = None

def extract_repo_name(model_input: str) -> str:
    """Helper function to extract the model name from a URL or return as is."""
    if model_input.startswith("https://huggingface.co/"):
        # Strip "https://huggingface.co/" part
        repo_name = model_input.replace("https://huggingface.co/", "")
        return repo_name
    return model_input  # Return as is if it's already in the right format

def download_model(model_name: str, base_dir: str, token: str) -> str:
    model_dir = os.path.join(base_dir, model_name.replace("/", "__"))
    abs_model_dir = os.path.abspath(model_dir)
    print(f"🚀 Downloading {model_name} into {abs_model_dir}...")
    os.makedirs(abs_model_dir, exist_ok=True)

    snapshot_download(
        repo_id=model_name,
        local_dir=abs_model_dir,
        local_dir_use_symlinks=False,
        token=token
    )
    print(f"✅ Finished downloading {model_name}.")
    return abs_model_dir

def get_token(cli_token: str = None) -> str:
    if cli_token:
        print("🔑 Using Hugging Face token from --token argument.")
        return cli_token

    token = os.environ.get("HUGGINGFACE_TOKEN")
    if token:
        print("🔑 Using Hugging Face token from environment variable.")
        return token

    token_input = input("Enter Hugging Face token: ").strip()
    if token_input:
        print("🔑 Using Hugging Face token provided manually.")
        return token_input

    raise ValueError(
        "Hugging Face token is required. Please provide it via:\n"
        "  1. --token argument\n"
        "  2. HUGGINGFACE_TOKEN or HF_TOKEN environment variable\n"
        "  3. Manual input when prompted"
    )

def main():
    parser = argparse.ArgumentParser(description="Download one or multiple HuggingFace model weights easily.")
    parser.add_argument('--models', type=str, help='Comma-separated model names or URLs (e.g., mistralai/Mistral-7B-v0.1, https://huggingface.co/bert-base-uncased)')
    parser.add_argument('--outdir', type=str, help='Base output directory to save models')
    parser.add_argument('--token', type=str, help='Hugging Face token to use (overrides env or default)')

    args = parser.parse_args()

    token = get_token(args.token)

    models_input = args.models
    if not models_input:
        models_input = input("Enter comma-separated HuggingFace model names or URLs: ").strip()
        if not models_input:
            print("❌ Model names cannot be empty.")
            return

    # Convert URLs to correct format (namespace/repo_name)
    model_list = [extract_repo_name(m.strip()) for m in models_input.split(",") if m.strip()]

    base_dir = args.outdir
    if not base_dir:
        base_dir = input("Enter the base directory to download models (press Enter to use ./downloaded_models): ").strip()
        if not base_dir:
            base_dir = "./downloaded_models"

    abs_base_dir = os.path.abspath(base_dir)
    os.makedirs(abs_base_dir, exist_ok=True)

    download_summary = []

    for model_name in model_list:
        try:
            model_dir = download_model(model_name, abs_base_dir, token)
            download_summary.append((model_name, model_dir))
        except Exception as e:
            print(f"❌ Failed to download {model_name}: {e}")

    if download_summary:
        print("\n📋 Download Summary:")
        for model_name, model_dir in download_summary:
            print(f" - {model_name} downloaded to {model_dir}")
    else:
        print("\n❌ No models were successfully downloaded.")

if __name__ == "__main__":
    main()
