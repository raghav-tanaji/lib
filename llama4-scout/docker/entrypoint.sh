#!/bin/bash
set -e # Exit immediately if a command exits with a non-zero status.

# --- Configuration ---
# Read environment variables, providing defaults if necessary
MODEL_ARG="${MODEL_NAME:-meta-llama/Llama-4-Scout-17B-16E-Instruct}"
TP_ARG="${TP_SIZE}"
MAX_LEN_ARG="${MAX_LEN}"
CACHE_ARG="${VLLM_DISABLE_COMPILE_CACHE:-1}"
OVERRIDE_CONFIG='{"attn_temperature_tuning": true}' # Define JSON string separately

# --- Build Command Array ---
# Use a bash array to safely handle arguments with spaces or special characters
cmd=(env "VLLM_DISABLE_COMPILE_CACHE=${CACHE_ARG}" vllm serve "${MODEL_ARG}")

# Append tensor parallel size if TP_ARG is set and non-empty
if [[ -n "${TP_ARG}" ]]; then
  cmd+=(--tensor-parallel-size "${TP_ARG}")
fi

# Append max model length if MAX_LEN_ARG is set and non-empty
if [[ -n "${MAX_LEN_ARG}" ]]; then
  cmd+=(--max-model-len "${MAX_LEN_ARG}")
fi

# Append other fixed arguments
# Pass the JSON string as a separate argument in the array
cmd+=(--override-generation-config "${OVERRIDE_CONFIG}")
cmd+=(--host "0.0.0.0")
cmd+=(--port "8000")

# --- Execute Command ---
# Log the command that will be run (using printf for safer formatting)
printf "Running vLLM with command: "
printf "%q " "${cmd[@]}" # %q quotes arguments safely for display
printf "\n"

# Use exec to replace the script process with the vllm process
exec "${cmd[@]}"