# Sample Knowledge Base

This is a sample document so you can test the RAG chatbot immediately.

## About This Project

This is a simple Retrieval-Augmented Generation (RAG) chatbot.  
It answers questions using only the documents you provide in the `docs/` folder.

## How RAG Works

1. Your documents are split into smaller chunks.
2. Each chunk is turned into a vector (embedding).
3. When you ask a question, the system finds the most relevant chunks.
4. Those chunks + your question are sent to an LLM.
5. The LLM generates an answer based on the retrieved context.

## Tips for Better Results

- Put clear, well-written documents in the `docs/` folder.
- Markdown (`.md`) and plain text (`.txt`) work best for beginners.
- You can add more files at any time and rebuild the vector store.

## Example Questions You Can Ask

- What is this project about?
- How does RAG work?
- What tips are given for better results?
