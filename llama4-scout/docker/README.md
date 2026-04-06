
# Llama-4-Scout-17B-16E using vllm 0.8.4

Create a docker image which support serving [llama-4-Scout-17B-16E-Instruct](https://huggingface.co/unsloth/Llama-4-Scout-17B-16E-Instruct/blob/main/config.json) using vllm

## vLLM Custom Docker Image
This repository contains a Dockerfile to build a custom Docker image for running the vLLM inference server. It uses an official NVIDIA PyTorch base image and includes vLLM and necessary dependencies.

### Prerequisites
Docker: Ensure Docker is installed and running.

NVIDIA GPU: An NVIDIA GPU compatible with the CUDA version in the base image (nvcr.io/nvidia/pytorch:23.10-py3) is required.

NVIDIA Container Toolkit: You must install the NVIDIA Container Toolkit to allow Docker containers to access the host's GPUs.

Hugging Face Account & Access (Optional): If using gated models (like many Llama variants), you need:

A Hugging Face account.

Explicit access granted to the specific model repository on the Hugging Face website.

A Hugging Face access token (read permissions are usually sufficient).

Building the Image
Save entrypoint.sh: Make sure the entrypoint.sh script (provided separately) is saved in the same directory as the Dockerfile.

Build: Navigate to the directory containing the Dockerfile and entrypoint.sh, then run:

```
docker build -t vllm-custom-image .
```
(You can replace vllm-custom-image with your preferred image name)

### Running the Container
The container uses an entrypoint script that starts the vllm serve command. You can configure the model and certain parameters using environment variables passed via the docker run -e flag.

#### Key docker run Flags:

```
--gpus all: Required to grant the container access to host GPUs.

--ipc=host: Recommended for inter-process communication needed by vLLM/PyTorch.

-p 8000:8000: Maps the container's port 8000 (where the API server runs) to the host's port 8000.

-it: Runs in interactive mode with a TTY (useful for seeing logs).

--rm: Automatically removes the container when it stops.

Configuration Environment Variables (-e):

MODEL_NAME: (Required) The Hugging Face model identifier to serve.

Default: "meta-llama/Llama-4-Scout-17B-16E-Instruct"

TP_SIZE: (Optional) Tensor Parallel size (--tensor-parallel-size).

Default: "8" (Set to "" to omit the argument and use vLLM's default).

MAX_LEN: (Optional) Maximum model length (--max-model-len).

Default: "1000000" (Set to "" to omit the argument).

VLLM_DISABLE_COMPILE_CACHE: (Optional) Set to 1 to disable CUDA kernel compilation cache.

Default: "1"

HUGGING_FACE_HUB_TOKEN: (Required for gated models) Your Hugging Face access token.

HF_HOME: (Optional) Path inside the container for Hugging Face cache (use with -v volume mount).
```

#### Example Commands:

#### Run with default model and settings:
```
# Make sure you have access to the default model and provide token if gated
docker run --gpus all -it --rm --ipc=host -p 8000:8000 \
  -e HUGGING_FACE_HUB_TOKEN=<your_actual_hf_token> \
  vllm-custom-image
```
#### Run with a different model and Tensor Parallel size 4:
```
docker run --gpus all -it --rm --ipc=host -p 8000:8000 \
  -e MODEL_NAME="mistralai/Mistral-7B-Instruct-v0.1" \
  -e TP_SIZE="4" \
  -e MAX_LEN="" \
  # -e HUGGING_FACE_HUB_TOKEN=... # Add if this model is gated
  vllm-custom-image
```

#### Run with cache mounted to host directory:

```
# Create cache dir on host first: mkdir -p /path/on/host/hf_cache
docker run --gpus all -it --rm --ipc=host -p 8000:8000 \
  -v /path/on/host/hf_cache:/hf_cache \
  -e HF_HOME=/hf_cache \
  -e HUGGING_FACE_HUB_TOKEN=<your_actual_hf_token> \
  vllm-custom-image
```

#### Invoking the Model
Once the container is running and the server has started (you'll see logs indicating it's ready), you can send requests to the OpenAI-compatible API endpoint (usually on port 8000).

Example using curl (run from your host machine):
```
curl http://localhost:8000/v1/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "meta-llama/Llama-4-Scout-17B-16E-Instruct",
        "prompt": "Explain the importance of Docker in one sentence:",
        "max_tokens": 50,
        "temperature": 0.7
    }'
```
Replace "model" with the identifier of the model you are currently serving in the container.

Adjust the "prompt" and other parameters ("max_tokens", "temperature", etc.) as needed. Refer to the vLLM documentation for API details.
