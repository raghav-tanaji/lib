from huggingface_hub import HfApi, login
import os

# Get token from environment variable
token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")

if not token:
    raise ValueError(
        "Hugging Face token not found. Please set HF_TOKEN or HUGGINGFACE_TOKEN environment variable.\n"
        "Example: export HF_TOKEN='your_token_here'"
    )

# Login using token (optional but good for testing)
login(token=token)

# Try fetching your user info
api = HfApi()
try:
    user_info = api.whoami(token=token)
    print("✅ Token is valid. Logged in as:", user_info["name"])
except Exception as e:
    print("❌ Invalid token or network issue:", str(e))
