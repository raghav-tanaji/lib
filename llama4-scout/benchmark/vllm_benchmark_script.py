import requests
import json
import time
import numpy as np
import random
from typing import List, Dict, Any, Tuple, Optional
from tabulate import tabulate # Import tabulate

# --- Configuration ---
VLLM_URL = "http://localhost:8000/v1/completions"
# Replace with the actual model identifier being served
MODEL_NAME = "meta-llama/Llama-4-Scout-17B-16E-Instruct"
#MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"

TEMPERATURE = 0.7 # Set desired temperature
PROMPT_FILE = "samples.txt" # Name of the file containing prompts
NUM_SAMPLES = 50 # Number of prompts to randomly sample

# --- Load and Sample Prompts from File ---
all_prompts_from_file: List[Dict[str, Any]] = []
print(f"Attempting to load prompts from file: {PROMPT_FILE}")
try:
    with open(PROMPT_FILE, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f):
            line = line.strip()
            if not line:
                continue # Skip empty lines
            try:
                # Parse each line as a JSON object
                data = json.loads(line)
                # Extract required fields, handling potential key errors and capitalization
                prompt = data.get("inputPrompt")
                # Check for both 'maxOutputTokens' and 'maxOutputToken'
                max_tokens = data.get("maxOutputTokens") or data.get("maxOutputToken")

                if prompt and max_tokens:
                    # Store with consistent keys expected by the script
                    all_prompts_from_file.append({
                        "inputPrompt": prompt,
                        "maxOutputTokens": max_tokens
                    })
                else:
                    print(f"Warning: Skipping line {line_num + 1} due to missing 'inputPrompt' or 'maxOutputToken(s)'.")

            except json.JSONDecodeError:
                print(f"Warning: Skipping line {line_num + 1} due to invalid JSON: {line[:100]}...") # Print start of line
            except Exception as e:
                 print(f"Warning: Skipping line {line_num + 1} due to unexpected error: {e}")


    print(f"Successfully loaded {len(all_prompts_from_file)} prompts from {PROMPT_FILE}.")

    # Randomly sample NUM_SAMPLES prompts
    if len(all_prompts_from_file) > 0:
        sample_size = min(NUM_SAMPLES, len(all_prompts_from_file))
        PROMPTS_DATA = random.sample(all_prompts_from_file, sample_size)
        print(f"Randomly selected {len(PROMPTS_DATA)} prompts for benchmarking.")
    else:
        print("Warning: No valid prompts loaded from file. Using empty list.")
        PROMPTS_DATA = []

except FileNotFoundError:
    print(f"Error: Prompt file '{PROMPT_FILE}' not found. Please ensure it's in the same directory.")
    print("Using fallback empty list for prompts.")
    PROMPTS_DATA = []
except Exception as e:
    print(f"An unexpected error occurred while reading the file: {e}")
    print("Using fallback empty list for prompts.")
    PROMPTS_DATA = []


# List to store results (prompt_tokens, completion_tokens, latency_ms)
results: List[Tuple[Optional[int], Optional[int], float]] = []
latencies: List[float] = [] # Store latencies in milliseconds

print(f"Sending {len(PROMPTS_DATA)} prompts to {VLLM_URL} using model {MODEL_NAME}...")
print(f"Ensure the tabulate library is installed: pip install tabulate")

# --- Main Loop ---
for i, item in enumerate(PROMPTS_DATA):
    prompt_text = item.get("inputPrompt")
    max_tokens = item.get("maxOutputTokens")

    if not prompt_text or not max_tokens:
        print(f"Skipping item {i+1}: Missing 'inputPrompt' or 'maxOutputTokens'.")
        continue

    # Construct the JSON payload for the API request
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt_text,
        "max_tokens": int(max_tokens), # Ensure max_tokens is an integer
        "temperature": TEMPERATURE,
        # Add other parameters like 'stop', 'top_p', etc. if needed
    }

    prompt_tokens_count: Optional[int] = None
    completion_tokens_count: Optional[int] = None
    latency_ms: float = 0.0

    try:
        # Record start time
        start_time = time.perf_counter()

        # Send POST request
        response = requests.post(VLLM_URL, headers={"Content-Type": "application/json"}, json=payload)
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)

        # Record end time
        end_time = time.perf_counter()
        latency_ms = (end_time - start_time) * 1000 # Keep in milliseconds for storage

        # Parse the JSON response
        response_data = response.json()

        # Extract token usage safely
        usage_data = response_data.get("usage")
        if usage_data:
            prompt_tokens_count = usage_data.get("prompt_tokens")
            completion_tokens_count = usage_data.get("completion_tokens")

        print(f"Prompt {i+1}/{len(PROMPTS_DATA)}: Success | Latency: {latency_ms:.2f} ms | Input Tokens: {prompt_tokens_count} | Output Tokens: {completion_tokens_count}")
        latencies.append(latency_ms) # Store latency in ms
        results.append((prompt_tokens_count, completion_tokens_count, latency_ms))

    except requests.exceptions.RequestException as e:
        print(f"Prompt {i+1}/{len(PROMPTS_DATA)}: Request failed: {e}")
        results.append((None, None, 0.0)) # Append placeholder for failed requests
    except json.JSONDecodeError as e:
        print(f"Prompt {i+1}/{len(PROMPTS_DATA)}: Failed to decode JSON response: {e}")
        results.append((None, None, latency_ms)) # Record latency even if JSON parsing fails
    except Exception as e:
        print(f"Prompt {i+1}/{len(PROMPTS_DATA)}: An unexpected error occurred: {e}")
        results.append((None, None, latency_ms)) # Record latency for other errors

    # Optional: Add a small delay between requests if needed
    # time.sleep(0.1)

# --- Calculate Statistics & Generate Table ---
if latencies:
    latencies_array_ms = np.array(latencies)

    # Calculate stats in milliseconds first
    min_latency_ms = np.min(latencies_array_ms)
    max_latency_ms = np.max(latencies_array_ms)
    p50_latency_ms = np.percentile(latencies_array_ms, 50) # Median
    p95_latency_ms = np.percentile(latencies_array_ms, 95)
    avg_latency_ms = np.mean(latencies_array_ms)

    # Convert stats to seconds for the table
    min_latency_s = min_latency_ms / 1000.0
    max_latency_s = max_latency_ms / 1000.0
    p50_latency_s = p50_latency_ms / 1000.0
    p95_latency_s = p95_latency_ms / 1000.0
    avg_latency_s = avg_latency_ms / 1000.0

    # Prepare data for tabulate
    headers = ["Model Name", "Min (s)", "Max (s)", "P50 (s)", "P95 (s)", "Avg (s)"]
    table_data = [
        [
            MODEL_NAME,
            min_latency_s,
            max_latency_s,
            p50_latency_s,
            p95_latency_s,
            avg_latency_s
        ]
    ]

    print("\n--- Latency Statistics Summary ---")
    # Use tabulate to print the formatted table
    # floatfmt=".3f" formats numbers to 3 decimal places
    # tablefmt="grid" creates a grid-like table
    print(tabulate(table_data, headers=headers, tablefmt="grid", floatfmt=".3f"))

else:
    print("\nNo successful requests were made to calculate latency statistics.")

# You can further process the 'results' list if needed
# e.g., calculate average tokens, save to CSV, etc.
# print("\nFull results (prompt_tokens, completion_tokens, latency_ms):")
# print(results)

