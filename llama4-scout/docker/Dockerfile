# Use the official NVIDIA PyTorch container as the base image
# This image includes Python, PyTorch, and CUDA libraries compatible with NVIDIA GPUs
FROM nvcr.io/nvidia/pytorch:23.10-py3

# Set the working directory inside the container
WORKDIR /workspace

# Set default environment variables for configuration
# These can be overridden during 'docker run -e VAR=value ...'
ENV MODEL_NAME="meta-llama/Llama-4-Scout-17B-16E-Instruct"
# Default tensor parallel size (set to "" to omit)
ENV TP_SIZE="8"
# Default max model length (set to "" to omit)
ENV MAX_LEN="1000000"
# Default cache setting
ENV VLLM_DISABLE_COMPILE_CACHE="1"

# Upgrade pip to the latest version
RUN python -m pip install --upgrade pip

# Install vLLM
# The -U flag ensures the latest version is installed
# PyTorch is already included in the base image, so no need to install it separately
RUN pip install -U vllm

# Install Hugging Face Hub library
# Needed for interacting with the Hub, e.g., using 'huggingface-cli login'
RUN pip install huggingface_hub

# (Optional) Set environment variable for Hugging Face cache if needed
# You might want to mount a volume to this path during 'docker run'
# ENV HF_HOME=/hf_cache
# RUN mkdir /hf_cache

# Copy the entrypoint script into the container
COPY entrypoint.sh /entrypoint.sh

# Make the entrypoint script executable
RUN chmod +x /entrypoint.sh

# Copy the README file into the container's workspace
COPY README.md /workspace/README.md

# Set the entrypoint script as the container's entrypoint
ENTRYPOINT ["/entrypoint.sh"]

# CMD is removed as ENTRYPOINT handles the command execution

