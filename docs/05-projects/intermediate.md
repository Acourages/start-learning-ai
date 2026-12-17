# Intermediate Projects

Once you finish the beginner projects, these intermediate projects will push your skills further.  
They require combining multiple concepts (RAG, agents, fine-tuning, evaluation, etc.).

Aim to complete at least **2–3** of these and document them well for your portfolio.

---

## Project 1: Advanced Personal Knowledge Base (Full RAG)

**Goal:** Build a high-quality RAG system over your own documents (notes, PDFs, articles).

**What you will practice:**
- Better chunking strategies
- Hybrid search (keyword + vector)
- Reranking
- Source citation
- Simple evaluation

**Suggested Stack:**
- LlamaIndex or LangChain
- Chroma / Qdrant
- `bge-small` or OpenAI embeddings
- Streamlit or Gradio UI
- Optional: Ragas for evaluation

**Stretch Goals:**
- Add memory (chat history)
- Support multiple file types (PDF, Markdown, websites)
- Show sources with every answer

---

## Project 2: AI Research Agent

**Goal:** Create an agent that can research any topic, gather information from the web, and produce a structured summary or report.

**What you will practice:**
- Tool calling
- Multi-step reasoning
- Web search integration
- Structured output

**Suggested Stack:**
- LangGraph or LangChain Agents
- DuckDuckGo / Tavily search
- GPT-4o-mini or Claude
- Optional: save results to Markdown or Notion

**Stretch Goals:**
- Let the agent ask clarifying questions
- Generate a full report with sections
- Add a critic agent that reviews the output

---

## Project 3: Resume & Job Matcher + Improvement Advisor

**Goal:** Build a system that compares a resume with a job description and suggests improvements.

**What you will practice:**
- Embeddings + similarity
- Prompt engineering
- Structured output (JSON)
- Practical real-world use case

**Suggested Stack:**
- Sentence Transformers or OpenAI embeddings
- LangChain
- Streamlit UI
- Optional: PDF resume parsing

**Features to include:**
- Match score
- Missing skills
- Suggested bullet points improvements
- Rewritten summary section

---

## Project 4: Fine-tuned Classifier or Specialist Model

**Goal:** Fine-tune a small model for a specific task (example: classify support tickets, detect sentiment in a niche domain, or classify research papers).

**What you will practice:**
- Dataset preparation
- Fine-tuning with Hugging Face
- Evaluation
- Deploying a fine-tuned model

**Suggested Stack:**
- Hugging Face Transformers + PEFT (LoRA)
- `distilbert` or `ModernBERT` / small Llama
- Simple Gradio interface

**Stretch Goals:**
- Compare base model vs fine-tuned model performance
- Push the model to Hugging Face Hub

---

## Project 5: Multi-Tool AI Agent (Personal Assistant)

**Goal:** Build an agent that can use multiple tools (search, calculator, code interpreter, weather, etc.) to solve user requests.

**What you will practice:**
- Multi-tool agents
- Memory
- Error handling
- Prompt design for tool use

**Suggested Stack:**
- LangGraph or LangChain
- Tools: web search, Python REPL, Wikipedia, etc.
- Streamlit chat interface

**Stretch Goals:**
- Add long-term memory (vector store)
- Let users upload files the agent can use
- Log every tool call for debugging

---

## Project 6: Local RAG + Agent (Privacy Focused)

**Goal:** Build a fully local system that works without sending data to external APIs.

**What you will practice:**
- Running local LLMs (Ollama)
- Local embeddings
- Local vector database
- Offline agents

**Suggested Stack:**
- Ollama (Llama 3.1 / Qwen / Mistral)
- Chroma or Qdrant (local)
- LlamaIndex or LangChain
- Streamlit

This project is especially impressive because it shows you understand the full stack and care about privacy.

---

## Recommended Order

1. Advanced RAG (Project 1)
2. AI Research Agent (Project 2)
3. Resume Matcher (Project 3) or Multi-Tool Agent (Project 5)
4. Local RAG (Project 6) or Fine-tuning (Project 4)

---

## Tips for Intermediate Projects

- Focus on **quality over quantity**
- Write a strong README for every project
- Add evaluation when possible (even simple metrics)
- Make the UI clean and usable
- Document what was hard and what you learned
- Put everything on GitHub and pin your best work

---

## Next Step

After building a few of these projects, learn how to present them properly:

**→ [Portfolio Guide](portfolio.md)**
