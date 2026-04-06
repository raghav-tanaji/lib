
# Hugging Face Model Downloader Docker Image

This Docker image allows you to download Hugging Face model weights easily. It supports both **interactive** and **non-interactive** execution modes and provides flexibility for usage through command-line arguments.

---

## 🚀 Quick Start

### **Docker Hub Repository**:  
`raghavtanaji524/hf-model-downloader:latest`

---

## 🛠 Requirements

- **Docker**: Make sure Docker is installed on your system.
- **Hugging Face Token**: You will need a Hugging Face token. If you don’t have one, create it at [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).

---

## 🚀 Usage

### 1. **Interactive Mode** (asks for inputs):

#### Command:

```bash
docker run --rm -it -v $(pwd):/app raghavtanaji524/hf-model-downloader
```

#### What Happens:
- **Model Names**: The script will prompt you to enter one or more **Hugging Face model names** or URLs.
- **Model Directory**: It will ask where to download the model files.
- **Token**: It will ask for your Hugging Face token (or use a default if not provided).

---

### 2. **Non-Interactive Mode** (with arguments):

#### Command with Arguments:

```bash
docker run --rm -v $(pwd):/app raghavtanaji524/hf-model-downloader --models mistralai/Mistral-7B-v0.1 --outdir ./downloaded_models --token hf_YOUR_TOKEN
```

#### What Happens:
- **Model Names**: Models specified in `--models` will be downloaded.
- **Output Directory**: Models will be downloaded to the directory provided with `--outdir`.
- **Token**: The provided token (`--token`) will be used for authentication.

---

### 3. **Non-Interactive Mode** (without arguments):

#### Command:

```bash
docker run --rm -v $(pwd):/app raghavtanaji524/hf-model-downloader --models mistralai/Mistral-7B-v0.1
```

#### What Happens:
- **Model Names**: Models specified in `--models` will be downloaded.
- **Output Directory**: If `--outdir` is not provided, it defaults to `./downloaded_models`.
- **Token**: The script will either use the default token or prompt for input.

---

## 📝 Parameters

### **--models** (Required):
Comma-separated list of Hugging Face model names or URLs to download. For example:

- `mistralai/Mistral-7B-v0.1`
- `https://huggingface.co/bert-base-uncased`

### **--outdir** (Optional):
Directory to save the models. If not specified, it defaults to `./downloaded_models`.

### **--token** (Optional):
Hugging Face API token for authentication. If not provided, it will use the default token or prompt you for one.

---

## 🧑‍💻 Examples

### **Interactive Mode** (asks for input)

```bash
docker run --rm -it -v $(pwd):/app raghavtanaji524/hf-model-downloader
```

1. **Enter Model Names**: The script will prompt you to enter comma-separated model names (e.g., `mistralai/Mistral-7B-v0.1`).
2. **Enter Output Directory**: If not provided, it will default to `./downloaded_models`.
3. **Enter Token**: If not provided, it will use the default token.

---

### **Non-Interactive Mode** (with parameters)

```bash
docker run --rm -v $(pwd):/app raghavtanaji524/hf-model-downloader --models mistralai/Mistral-7B-v0.1 --outdir ./models --token hf_YOUR_TOKEN
```

This will:
- Download `mistralai/Mistral-7B-v0.1` into the `./models` directory.
- Use the provided token for authentication.

---

## 💡 Notes

- **Model URLs**: You can provide either model names (e.g., `mistralai/Mistral-7B-v0.1`) or complete Hugging Face URLs (e.g., `https://huggingface.co/mistralai/Mistral-7B-v0.1`). The script will automatically handle the conversion.
  
- **Default Token**: If no token is provided, the script will use a default token or ask you to enter one.

---

## 🏗 Build the Docker Image

1. Clone the repository (or copy the `Dockerfile` and `download_model.py` into a directory).
2. Build the Docker image:

```bash
docker build -t raghavtanaji524/hf-model-downloader .
```

---

## 📤 Push to Docker Hub

To push the image to Docker Hub:

1. **Login** to Docker Hub:

```bash
docker login
```

2. **Tag the image**:

```bash
docker tag hf-model-downloader raghavtanaji524/hf-model-downloader:latest
```

3. **Push the image**:

```bash
docker push raghavtanaji524/hf-model-downloader:latest
```

---

## 🛠 Development

### **Updating the Image**:
1. Make changes to the `download_model.py` script or other files.
2. Rebuild the Docker image using:

```bash
docker build -t raghavtanaji524/hf-model-downloader .
```

3. Push the updated image to Docker Hub:

```bash
docker push raghavtanaji524/hf-model-downloader:latest
```

---

## 📚 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
