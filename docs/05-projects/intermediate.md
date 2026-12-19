# Intermediate Projects

These projects are designed to push you beyond tutorials.  
They require combining multiple concepts (RAG, agents, evaluation, fine-tuning, etc.) into something that actually works end-to-end.

**Goal of this page:** Help you complete 2–3 solid intermediate projects that look good in a portfolio.

---

## How to Use This Page

1. Finish at least 2 beginner projects first.
2. Pick **one** intermediate project and finish it before starting another.
3. Focus on quality: clean code, good README, and a working demo.
4. Document what was hard and what you learned — this is valuable.

**Recommended order:**
1. Advanced Personal Knowledge Base (Full RAG)
2. AI Research Agent
3. Resume & Job Matcher + Improvement Advisor
4. Multi-Tool AI Agent (Personal Assistant)
5. Fine-tuned Classifier or Specialist Model
6. Local RAG + Agent (Privacy Focused)

---

## Project 1: Advanced Personal Knowledge Base (Full RAG)

**Goal:** Build a high-quality RAG system over your own documents that feels useful in daily life.

**Estimated time:** 10–20 hours  
**Difficulty:** ★★★☆☆

### Prerequisites
- Completed the basic RAG project (or equivalent)
- Comfortable with LangChain or LlamaIndex
- Understand chunking, embeddings, and retrieval basics

### What you will practice
- Better chunking strategies
- Hybrid search (keyword + vector)
- Reranking
- Source citation
- Basic evaluation of retrieval quality
- Building a usable chat interface with memory

### Suggested Stack
- **Framework:** LlamaIndex or LangChain
- **Vector store:** Chroma, Qdrant, or FAISS
- **Embeddings:** `BAAI/bge-small-en-v1.5` or OpenAI embeddings
- **LLM:** GPT-4o-mini, Claude, Groq, or local via Ollama
- **UI:** Streamlit or Gradio
- **Optional:** Ragas or simple custom metrics for evaluation

### Step-by-step

1. **Prepare a real document set**  
   Use your own notes, PDFs, documentation, or exported articles (at least 20–50 pages of content).

2. **Improve chunking**  
   Experiment with different `chunk_size` and `chunk_overlap`. Try semantic chunking if available.

3. **Add hybrid search**  
   Combine vector similarity with keyword search (BM25) for more robust retrieval.

4. **Add reranking**  
   Use a cross-encoder or a simple LLM-based reranker on the top retrieved chunks.

5. **Show sources**  
   Every answer should display the source documents (filename + relevant snippet).

6. **Add chat memory**  
   The system should remember previous turns in the conversation.

7. **Build a clean UI**  
   Streamlit or Gradio with a chat interface, file upload, and source display.

8. **Evaluate (even simply)**  
   Create 10–15 test questions and check whether the correct documents are retrieved.

### Stretch Goals
- Support multiple file types (PDF, Markdown, websites, Notion export)
- Add metadata filtering (by date, folder, tag)
- Implement query rewriting before retrieval
- Add a simple evaluation dashboard

### Portfolio tip
This project is very strong if you can show:
- Before/after retrieval quality
- Clean source citations
- A real use case (your own knowledge base)

---

## Project 2: AI Research Agent

**Goal:** Create an agent that can research any topic, gather information from the web, and produce a structured, useful summary or report.

**Estimated time:** 10–18 hours  
**Difficulty:** ★★★☆☆

### Prerequisites
- Basic understanding of agents and tool calling
- Completed the Agents lesson

### What you will practice
- Tool calling and multi-step reasoning
- Web search integration
- Structured output
- Prompt design for reliable agents
- Error handling and retries

### Suggested Stack
- **Framework:** LangGraph or LangChain Agents
- **Search:** Tavily, DuckDuckGo, or SerpAPI
- **LLM:** GPT-4o-mini, Claude 3.5, or strong open models
- **UI:** Streamlit chat interface (optional but recommended)
- **Output:** Markdown report

### Step-by-step

1. **Define the agent’s job clearly**  
   Example: “Research a topic and produce a structured summary with key points, sources, and a short conclusion.”

2. **Set up a reliable search tool** and test it independently.

3. **Create a simple ReAct-style agent** first (reason → act → observe loop).

4. **Force structured output**  
   Ask the agent to return sections like:
   - Key findings
   - Important details
   - Sources
   - Open questions / limitations

5. **Add observability**  
   Print or log every tool call and intermediate thought so you can debug.

6. **Improve reliability**  
   Add retries, max iterations, and clear instructions about when to stop searching.

7. **Wrap it in a simple interface** so a user can type a topic and get a report.

### Stretch Goals
- Let the agent ask clarifying questions before researching
- Generate a full multi-section Markdown report
- Add a second “critic” agent that reviews and improves the output
- Save reports automatically with timestamps
- Support follow-up questions on the same research session

### Portfolio tip
Show an example research report in the README. This makes the project much more impressive.

---

## Project 3: Resume & Job Matcher + Improvement Advisor

**Goal:** Build a practical tool that compares a resume with a job description and gives actionable feedback.

**Estimated time:** 8–15 hours  
**Difficulty:** ★★★☆☆

### Prerequisites
- Comfortable with embeddings and prompt engineering
- Basic experience with Streamlit or Gradio

### What you will practice
- Embeddings + similarity scoring
- Structured LLM output (JSON)
- Practical prompt engineering
- Real-world product thinking
- Optional: PDF parsing

### Suggested Stack
- Embeddings: Sentence Transformers or OpenAI
- LLM: GPT-4o-mini / Claude / Groq
- UI: Streamlit
- PDF parsing: `pypdf` or `pdfplumber`
- Optional: LangChain for orchestration

### Step-by-step

1. **Accept two inputs:** resume + job description (text or PDF).

2. **Compute a similarity score** using embeddings as a baseline signal.

3. **Design a strong analysis prompt** that returns structured feedback:
   - Overall match score (0–100)
   - Strong matching points
   - Missing skills / keywords
   - Suggested bullet point improvements
   - Rewritten professional summary (optional)

4. **Parse the LLM response into clean sections** in the UI.

5. **Make the interface usable**  
   Side-by-side view, clear scores, and copyable suggestions.

6. **Test with real examples** (your own resume + real job posts).

### Example output structure
```text
Match Score: 74/100

Strong matches:
- Strong Python and data analysis experience
- Previous work with APIs and automation

Gaps:
- No mention of cloud platforms (AWS/GCP)
- Limited quantifiable impact in bullet points

Suggested improvements:
- Add metrics to your achievements
- Include a dedicated Skills section with missing keywords
- Rewrite the summary to better mirror the job language
```

### Stretch Goals
- Support PDF resume upload
- Compare one resume against multiple job descriptions
- Generate a rewritten version of the resume summary or selected bullets
- Export feedback as Markdown or PDF
- Add a “tailor my resume” mode

### Portfolio tip
This is a very practical project. Many people immediately understand its value.

---

## Project 4: Multi-Tool AI Agent (Personal Assistant)

**Goal:** Build an agent that can use multiple tools (search, calculator, code interpreter, etc.) to solve real user requests.

**Estimated time:** 12–20 hours  
**Difficulty:** ★★★★☆

### Prerequisites
- Solid understanding of tool calling
- Experience with at least one agent framework

### What you will practice
- Multi-tool agents
- Memory management
- Error handling and tool selection
- Prompt design for tool use
- Building a chat interface with tool visibility

### Suggested Stack
- LangGraph (recommended) or LangChain
- Tools: web search, Python REPL, Wikipedia, weather, etc.
- LLM with good tool-calling support
- Streamlit or custom chat UI
- Optional: long-term memory with a vector store

### Step-by-step

1. **Start with 2–3 tools only** (search + calculator is a good beginning).

2. **Make tool selection reliable**  
   Clear tool descriptions and good system prompts matter more than people think.

3. **Add conversation memory** so the agent can refer to previous messages.

4. **Show tool usage in the UI**  
   Users (and you) should be able to see which tools were called and why.

5. **Handle failures gracefully**  
   What happens when a tool fails or returns nothing useful?

6. **Expand the toolset gradually** once the core loop is stable.

### Stretch Goals
- Add long-term memory (vector store of past conversations)
- Let users upload files the agent can use
- Log every tool call for debugging and analysis
- Add a “plan then execute” pattern
- Support user confirmation before certain actions

### Portfolio tip
A short video or GIF showing the agent using multiple tools is very effective.

---

## Project 5: Fine-tuned Classifier or Specialist Model

**Goal:** Fine-tune a small model for a specific, useful task and demonstrate the improvement over the base model.

**Estimated time:** 12–25 hours  
**Difficulty:** ★★★★☆

### Prerequisites
- Comfortable with Hugging Face Transformers
- Basic understanding of training loops and evaluation metrics

### What you will practice
- Dataset preparation and cleaning
- Fine-tuning with Hugging Face + PEFT (LoRA)
- Proper evaluation
- Model card / documentation
- Optional: pushing the model to the Hugging Face Hub

### Suggested Stack
- Hugging Face Transformers + PEFT (LoRA)
- Base models: DistilBERT, ModernBERT, or a small Llama/Mistral
- Datasets library
- Simple Gradio demo
- Optional: Weights & Biases for experiment tracking

### Step-by-step

1. **Choose a clear, narrow task**  
   Examples: support ticket classification, sentiment in a specific domain, topic classification, toxicity detection, etc.

2. **Prepare a clean dataset**  
   Even a few hundred high-quality examples can work well for classification.

3. **Set up a baseline**  
   Evaluate the base model (or a zero-shot approach) first.

4. **Fine-tune with LoRA**  
   Keep it efficient and reproducible.

5. **Evaluate properly**  
   Accuracy, F1, confusion matrix, and a few qualitative examples.

6. **Build a small demo** so others can try the model.

7. **Document the results**  
   Show the improvement over the baseline clearly.

### Stretch Goals
- Push the model to the Hugging Face Hub
- Compare multiple base models
- Add error analysis (where does the model still fail?)
- Quantize the model for faster inference

### Portfolio tip
Showing a clear before/after comparison (base model vs fine-tuned) makes this project stand out.

---

## Project 6: Local RAG + Agent (Privacy Focused)

**Goal:** Build a fully local system that works without sending private data to external APIs.

**Estimated time:** 15–25 hours  
**Difficulty:** ★★★★☆

### Prerequisites
- Experience with RAG and agents
- Willingness to work with local models (Ollama recommended)

### What you will practice
- Running local LLMs (Ollama)
- Local embeddings and vector stores
- Offline RAG pipelines
- Combining RAG with local agents
- Thinking about privacy and deployment constraints

### Suggested Stack
- **LLM:** Ollama (Llama 3.1, Qwen, Mistral, Phi, etc.)
- **Embeddings:** local sentence-transformers models
- **Vector store:** Chroma or Qdrant (local)
- **Framework:** LlamaIndex or LangChain
- **UI:** Streamlit

### Step-by-step

1. **Get a local LLM running reliably** with Ollama.

2. **Build a local RAG pipeline** first (no agents yet).

3. **Add a simple agent layer** on top that can decide when to retrieve vs when to answer directly.

4. **Test completely offline** (disconnect from the internet if possible).

5. **Optimize for speed and quality**  
   Model size vs quality trade-offs matter a lot here.

6. **Document the setup clearly** so others can reproduce it.

### Stretch Goals
- Support both local and cloud LLMs with a simple switch
- Add document upload + automatic indexing
- Implement basic conversation memory locally
- Package it so it’s easy for others to run

### Portfolio tip
This project signals maturity. It shows you understand the full stack and care about real constraints (privacy, cost, offline use).

---

## General Tips for Intermediate Projects

- **Quality > quantity.** Two excellent projects beat five half-finished ones.
- Always include a strong README with:
  - Clear problem statement
  - Demo (screenshot, GIF, or video)
  - How to run it
  - What you learned
  - Limitations and future improvements
- Add even simple evaluation when possible.
- Make the UI clean enough that someone else can understand it in 30 seconds.
- Write about what was difficult — this is often the most interesting part.

---

## What to Do Next

After completing 2–3 of these projects:

→ Go to the **[Portfolio Guide](portfolio.md)** and learn how to present your work properly.  
→ Pin your best projects on your GitHub profile.  
→ Share what you built (LinkedIn, X, Discord, etc.).

Building is the real curriculum.
