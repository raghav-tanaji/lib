# Use official Python slim image for small size
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install required package
RUN pip install --no-cache-dir huggingface_hub

# Copy script into container
COPY download_model.py .

# Default command (can be overridden during `docker run`)
ENTRYPOINT ["python", "download_model.py"]