# Personal Knowledge Chatbot (Simple RAG)

A chatbot that answers questions using **your own documents**.

## Quick Start

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate          # Mac / Linux
# .venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Put your own .md or .txt files in the docs/ folder

# 4. Choose an LLM in app.py (OpenAI, Groq, or Ollama)

# 5. Run
python app.py
```

## LLM Options

| Provider | Notes |
|----------|-------|
| **Ollama** (default) | Free & local. Install from ollama.com and run `ollama pull llama3.2` |
| **Groq** | Very fast free tier. Set `GROQ_API_KEY` |
| **OpenAI** | Set `OPENAI_API_KEY` |

Edit the LLM section in `app.py` to switch providers.

## Project Structure

```
03-personal-rag-chatbot/
├── app.py
├── docs/
│   └── sample.md          # Example document
├── requirements.txt
└── README.md
```

## What you will learn

- Document loading & chunking
- Embeddings
- Vector search with Chroma
- Building a simple RAG chain
- Creating a usable chat interface

## Stretch Goals

- Show the source documents with every answer
- Support PDF files (`pypdf`)
- Add chat memory
- Let users upload new documents on the fly
- Deploy on Hugging Face Spaces or Railway
