# Modern Tools for Generative AI (2026)

This page covers the practical tools you will actually use when building Generative AI applications.

You don’t need to learn all of them.  
Start with the essentials, then add tools only when you need them.

---

## 1. LLM Providers (The Models)

| Provider | Best For | Notes |
|----------|----------|-------|
| **OpenAI** | Highest quality, easiest start | GPT-4o, GPT-4o-mini |
| **Anthropic** | Strong reasoning & long context | Claude 3.5 / 4 family |
| **Google** | Good performance + free tier | Gemini models |
| **Groq** | Extremely fast inference | Great for demos and low latency |
| **OpenRouter** | Access many models with one API | Very convenient |
| **Together / Fireworks** | Fast + affordable open models | Good for production |
| **Ollama / LM Studio** | Running models locally | Privacy + free |

**Recommendation for beginners:**  
Start with OpenAI or Groq + OpenRouter. Add local models (Ollama) later.

---

## 2. Frameworks for Building AI Apps

### LangChain
Most popular framework for building LLM applications.  
Good for: RAG, agents, chains, tool calling.

```bash
pip install langchain langchain-openai langchain-community
```

### LlamaIndex
Excellent when your app is heavily focused on documents and retrieval.

```bash
pip install llama-index
```

### LangGraph
Best choice when you need controllable, multi-step agents and complex workflows.

```bash
pip install langgraph
```

**Simple rule:**
- Just starting → **LangChain**
- Heavy document/RAG focus → **LlamaIndex**
- Complex agents → **LangGraph**

---

## 3. Vector Databases (for RAG)

| Tool | Best For | Notes |
|------|----------|-------|
| **Chroma** | Local development & learning | Easiest to start with |
| **FAISS** | Fast local search | Great with LangChain |
| **Qdrant** | Production + local | Very popular in 2026 |
| **Pinecone** | Fully managed | Easy but paid |
| **Weaviate** | Hybrid search | Strong features |

**Beginner recommendation:** Start with **Chroma** or **FAISS**.

---

## 4. UI Tools (Turn your code into an app)

| Tool | Best For |
|------|----------|
| **Streamlit** | Fastest way to build simple AI apps |
| **Gradio** | Great for demos and Hugging Face Spaces |
| **Chainlit** | Chat-focused interfaces |
| **NiceGUI / Reflex** | More flexible web apps |

Example (Streamlit):

```python
import streamlit as st

st.title("My AI App")
user_input = st.text_input("Ask something:")
if user_input:
    st.write("Response will appear here")
```

---

## 5. Local Models & Running Offline

| Tool | Purpose |
|------|--------|
| **Ollama** | Easiest way to run LLMs locally |
| **LM Studio** | Nice GUI for local models |
| **vLLM** | High-performance serving |
| **Hugging Face Transformers** | Full control over models |

Popular local models in 2026:
- Llama 3.1 / 3.2 / 3.3
- Mistral / Mixtral
- Qwen2.5
- Phi-3 / Phi-4
- Gemma 2

---

## 6. Evaluation & Observability

When your app grows, you need to measure quality:

| Tool | Purpose |
|------|--------|
| **LangSmith** | Tracing & debugging LangChain apps |
| **Phoenix (Arize)** | Open-source observability |
| **Ragas** | Evaluating RAG systems |
| **TruLens** | Alternative evaluation framework |

---

## 7. Recommended Stacks (2026)

### Simple RAG Chatbot
- LLM: GPT-4o-mini or Claude
- Framework: LangChain or LlamaIndex
- Vector DB: Chroma
- UI: Streamlit or Gradio

### Local RAG (Private Data)
- LLM: Ollama (Llama 3.1 or Qwen)
- Framework: LlamaIndex
- Vector DB: Chroma or Qdrant
- UI: Streamlit

### AI Agent
- LLM: GPT-4o or Claude
- Framework: LangGraph or LangChain
- Tools: Search, code interpreter, APIs
- Optional: Memory + vector store

---

## 8. What You Should Learn First

Focus on this order:

1. Calling an LLM with Python (OpenAI or Groq)
2. Building a simple RAG system
3. Making a basic UI with Streamlit or Gradio
4. Turning it into a simple agent
5. Only then explore more tools

---

## Practice Ideas

1. Build a simple chatbot using OpenAI or Groq.
2. Create a RAG system over a PDF using Chroma + LangChain.
3. Turn one of your projects into a Streamlit app.
4. Run a small model locally with Ollama.

---

## Next Step

Now that you know the tools, go build something:

**→ [Beginner Projects](../05-projects/beginner.md)**

or continue improving your skills with:

**→ [AI Agents](agents.md)**
