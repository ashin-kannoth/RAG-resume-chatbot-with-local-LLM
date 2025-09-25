# Resume RAG Chatbot (Local, CPU-Only)

A Retrieval-Augmented Generation (RAG) chatbot that answers questions about your resume using open-source local LLMs (e.g., Mistral, Llama 2) with embeddings and vector search. Works on CPU, no GPU required!

## Features

- Reads your resume from `.docx`
- Splits and embeds resume sections
- Stores embeddings in FAISS for fast similarity search
- Retrieves relevant resume chunks for questions
- Runs a quantized LLM locally (e.g., Mistral, Llama 2) using `llama-cpp-python`
- Answers queries in natural language

## Setup

### 1. Install Python 3.10 or 3.11

**Required:** For best compatibility, use Python 3.10 or 3.11.

### 2. Install requirements

```bash
pip install -r requirements.txt
```

### 3. Download a Quantized GGUF Model

- Download a quantized `.gguf` LLM from [TheBloke's Hugging Face](https://huggingface.co/TheBloke)  
  (e.g., `Mistral-7B-Instruct-v0.2.Q4_K_M.gguf`)
- Place it in a known location (e.g., `C:\models\mistral-7b-instruct.Q4_K_M.gguf`).

### 4. Set up your resume file

- Place your resume as a `.docx` file (e.g., `Ashin_K_ATS_Resume.docx`) in your project folder.

### 5. Edit the script

- Set the correct path for your resume and the GGUF model in the script.

### 6. Run the chatbot

```bash
python resume_rag_chatbot.py
```

Ask questions like:
- "What AI/ML projects have you done?"
- "List your technical skills."
- "Describe your education background."

Type `exit` to quit.

## Example File Structure

```
resume_rag_chatbot.py
requirements.txt
README.md
Ashin_K_ATS_Resume.docx
```

## License

This project is for educational and personal use. Adapt as you wish!
