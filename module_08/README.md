# CIT-95 Local Research Assistant

A local Streamlit app with two agents. The researcher searches the live web and gathers notes; the writer turns those notes into a markdown report with source links. The selected quantized GGUF model is downloaded into this project's `models/` folder and run locally with `llama-cpp-python`.

## Requirements

- Python 3.10 or newer
- Enough free disk space and memory for the model you choose (the default Qwen3 8B Q4_K_M file is about 5 GB)
- An internet connection to download a model and search the web

## Setup

Use Python 3.10 or newer. On this Mac, use the Anaconda Python 3.12 executable explicitly; `python3` may resolve to an older system Python. From this folder, create and activate a fresh virtual environment:

```bash
/opt/anaconda3/bin/python3.12 -m venv .venv-gguf
source .venv-gguf/bin/activate
python --version
```

On Apple Silicon, use Apple Clang and enable Metal when installing the pinned dependencies. This avoids accidentally selecting Homebrew LLVM from `PATH`:

```bash
unset CC CXX CMAKE_ARGS CMAKE_C_COMPILER CMAKE_CXX_COMPILER
export CC="$(xcrun --find clang)"
export CXX="$(xcrun --find clang++)"
export CMAKE_ARGS="-DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_APPLE_SILICON_PROCESSOR=arm64 -DGGML_METAL=on"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`llama-cpp-python` builds `llama.cpp` during installation. For Intel Macs or other systems, follow its installation instructions for the correct compiler and hardware backend. Although the Apple Silicon build enables Metal, the app currently sets `n_gpu_layers=0`, so inference runs on the CPU.

## Download and manage models

Start the app:

```bash
streamlit run app.py
```

In the sidebar, the default repository is `Qwen/Qwen3-8B-GGUF`. Select **Find GGUF files**, choose a quantization such as `Qwen3-8B-Q4_K_M.gguf`, then select **Download model**. Downloads go into the project's `models/` folder. You can select any downloaded GGUF model from **Local GGUF model**; the list shows each filename and its size. Only the selected model is loaded for inference.

You can enter another public Hugging Face model repository. For gated repositories, sign in with `hf auth login` before starting the app. Choose a GGUF file that fits your computer's memory and disk space. Model files stay local and are excluded from Git.

## Run research

Enter a research question in the chat box. The researcher searches the live web, then the writer creates the report with source links. For example: “Research the latest NASA Artemis program milestones and summarize the current status, next milestone, and sources.”

The sidebar controls temperature and output length. The engine uses a 4096-token context window and a fixed top-p of 0.9 for more consistent tool-call formatting.

## Demo walkthrough

1. Follow the model download steps above, then launch the app with `streamlit run app.py`.
2. Enter a current research question.
3. Show the researcher search status, the writer status, and the report's source links.

Record these steps with your screen recording tool to produce the requested short demo video.

## Project files

- `app.py` is the Streamlit interface and local model manager.
- `agent_engine.py` downloads GGUF files and runs the local two-agent loop.
- `tools.py` searches DuckDuckGo and retrieves page text.
- `requirements.txt` lists the Python dependencies.
