# Modern Tools for Generative AI (Late 2026)

This page covers the practical tools you will actually use when building Generative AI applications.

You don’t need to learn all of them.  
Start with the essentials, then add tools only when you need them.

---

## 1. LLM Providers (The Models)

| Provider | Best For | Notes (late 2026) |
|----------|----------|-------------------|
| **OpenAI** | Highest quality, coding, agents | GPT-6.3 Astra (flagship), GPT-6.2 Sol (everyday) |
| **Anthropic** | Strong reasoning & long agent runs | Claude Opus 5.6 / Claude Fable 5.2 (top tier), Claude Sonnet 5.6 (best balance) |
| **Google** | Speed, long context, multimodal | Gemini 4 family (Neon, Carbon, etc.) |
| **xAI** | Fast inference + real-time search | Grok models |
| **Groq / Fireworks / Together** | Extremely fast / affordable inference | Great for demos and production |
| **OpenRouter** | Access many models with one API | Very convenient for experimentation |
| **Ollama / LM Studio** | Running models locally | Privacy + free |

**Open-weight models worth knowing:**
- Qwen3.8 / Qwen4 series
- DeepSeek V4
- Kimi K3
- Strong local options via Ollama (Llama successors, Qwen, Phi-class, etc.)

**Recommendation for beginners:**  
Start with a mid-tier model (Claude Sonnet 5.6, GPT-6.2 Sol, or Gemini) via OpenAI / Anthropic / OpenRouter. Add local models (Ollama) later.

---

## 2. Frameworks for Building AI Apps

### LangChain + LangGraph
Still the most widely used stack.  
- **LangChain** → quick chains, RAG, tool calling  
- **LangGraph** → controllable, multi-step agents and complex workflows (recommended for serious agents)

```bash
pip install langchain langchain-openai langgraph langchain-community
```

### LlamaIndex
Excellent when your app is heavily focused on documents and retrieval.

```bash
pip install llama-index
```

### CrewAI
Best for multi-agent teams with clear roles (researcher, writer, critic, etc.).

```bash
pip install crewai
```

### Other notable options (2026)
- **Microsoft Agent Framework** — successor to AutoGen + Semantic Kernel (AutoGen is archived)
- **Pydantic AI** — typed, lightweight agents
- **OpenAI Agents SDK** / **Claude Agent SDK** — official SDKs from the providers

**Simple rule:**
- Just starting → **LangChain**
- Heavy document/RAG focus → **LlamaIndex**
- Complex / controllable agents → **LangGraph**
- Role-based multi-agent teams → **CrewAI**

---

## 3. Vector Databases (for RAG)

| Tool | Best For | Notes |
|------|----------|-------|
| **Chroma** | Local development & learning | Easiest to start with |
| **FAISS** | Fast local search | Great with LangChain |
| **Qdrant** | Production + local | Very popular |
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

Popular local / open models in late 2026:
- Qwen3.8 / Qwen4
- DeepSeek V4 (and distilled variants)
- Strong Llama-class and Phi-class models available via Ollama

---

## 6. Evaluation & Observability

When your app grows, you need to measure quality:

| Tool | Purpose |
|------|--------|
| **LangSmith** | Tracing & debugging LangChain / LangGraph apps |
| **Phoenix (Arize)** | Open-source observability |
| **Ragas** | Evaluating RAG systems |
| **TruLens** | Alternative evaluation framework |

---

## 7. Recommended Stacks (Late 2026)

### Simple RAG Chatbot
- LLM: Claude Sonnet 5.6, GPT-6.2 Sol, or a strong open model
- Framework: LangChain or LlamaIndex
- Vector DB: Chroma
- UI: Streamlit or Gradio

### Local RAG (Private Data)
- LLM: Ollama (Qwen / Llama-class)
- Framework: LlamaIndex or LangChain
- Vector DB: Chroma or Qdrant
- UI: Streamlit

### AI Agent
- LLM: Claude Opus / Fable or GPT-6.x (stronger models help a lot)
- Framework: **LangGraph** (control) or **CrewAI** (role-based teams)
- Tools: Search, code interpreter, APIs, MCP servers
- Optional: Memory + vector store

---

## 8. What You Should Learn First

Focus on this order:

1. Calling an LLM with Python (OpenAI, Anthropic, or OpenRouter)
2. Building a simple RAG system
3. Making a basic UI with Streamlit or Gradio
4. Turning it into a simple agent (start with LangGraph or CrewAI)
5. Only then explore more tools

---

## Practice Ideas

1. Build a simple chatbot using OpenAI, Anthropic, or Groq.
2. Create a RAG system over a PDF using Chroma + LangChain.
3. Turn one of your projects into a Streamlit app.
4. Run a small model locally with Ollama.

---

## Next Step

Now that you know the tools, go build something:

**→ [Beginner Projects](../05-projects/beginner.md)**

or continue improving your skills with:

**→ [AI Agents](agents.md)**
