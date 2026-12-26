# Beginner Projects

The best way to learn AI is by building.  
These projects are designed to be finished. Start small, make something that works, then improve it.

**Goal of this page:** Help you complete 2–3 solid projects you can put on GitHub.

---

## Starter Templates Available

Every project below has a ready-to-run starter template:

→ **[Browse all templates](../../templates/)**

| Project | Template |
|---------|----------|
| Sentiment Analysis | [01-sentiment-analysis](../../templates/01-sentiment-analysis/) |
| Image Classifier | [02-image-classifier](../../templates/02-image-classifier/) |
| Personal RAG Chatbot | [03-personal-rag-chatbot](../../templates/03-personal-rag-chatbot/) |
| Research Agent | [04-research-agent](../../templates/04-research-agent/) |
| Resume Matcher | [05-resume-matcher](../../templates/05-resume-matcher/) |

Copy the folder, install the requirements, and start building immediately.

---

## How to Use This Page

1. Pick **one** project and finish it before starting another.
2. Start from the template (recommended) or build from scratch.
3. Put every project on GitHub with a clear README.
4. Aim for something that actually runs (even if the UI is basic).
5. After finishing, write 3–5 bullet points about what you learned.

**Recommended order:**
1. Sentiment Analysis App (easiest)
2. Image Classifier with Transfer Learning
3. Personal Knowledge Chatbot (Simple RAG)
4. AI Research Agent
5. Resume / Job Description Matcher

---

## Project 1: Sentiment Analysis App

**Goal:** Build a small app that classifies any text as positive, negative, or neutral.

**Estimated time:** 2–4 hours  
**Difficulty:** ★☆☆☆☆  
**Starter template:** [templates/01-sentiment-analysis](../../templates/01-sentiment-analysis/)

### Prerequisites
- Basic Python
- Virtual environment set up

### What you will practice
- Using Hugging Face `pipeline`
- Basic NLP concepts
- Turning a model into a simple interactive tool
- Creating a web UI with Gradio

### Tech Stack
- `transformers`
- `torch`
- `gradio`

### Quick Start with Template

```bash
cd templates/01-sentiment-analysis
python -m venv .venv
source .venv/bin/activate          # Mac / Linux
pip install -r requirements.txt
python app.py
```

### Stretch Goals
- Support multiple languages
- Show confidence score with a progress bar
- Let the user choose different models
- Add a history of previous analyses
- Deploy it on Hugging Face Spaces

---

## Project 2: Image Classifier with Transfer Learning

**Goal:** Fine-tune a pre-trained model to classify your own images (e.g. cats vs dogs, or any 2–5 classes you choose).

**Estimated time:** 4–8 hours  
**Difficulty:** ★★☆☆☆  
**Starter template:** [templates/02-image-classifier](../../templates/02-image-classifier/)

### Prerequisites
- Comfortable with Python and basic NumPy
- Some understanding of neural networks (you can do this after the Computer Vision lesson)

### What you will practice
- Transfer learning
- Data loading and augmentation
- Training loop basics
- Evaluating a model

### Tech Stack
- `torch` + `torchvision`
- `PIL` / `matplotlib`
- `gradio` for the demo interface

### Quick Start with Template

```bash
cd templates/02-image-classifier
pip install -r requirements.txt

# 1. Organize your images under data/train and data/val
# 2. Train
python train.py

# 3. Run the demo
python app.py
```

### Stretch Goals
- Try a different architecture (EfficientNet, Vision Transformer)
- Add more classes
- Save the best model and load it later
- Deploy a simple demo

### Tips
- Start with a very small dataset to make sure the pipeline works before scaling up.
- Use Google Colab if you don’t have a GPU.

---

## Project 3: Personal Knowledge Chatbot (Simple RAG)

**Goal:** Create a chatbot that answers questions using *your own* documents (notes, PDFs, Markdown files, etc.).

**Estimated time:** 5–10 hours  
**Difficulty:** ★★★☆☆  
**Starter template:** [templates/03-personal-rag-chatbot](../../templates/03-personal-rag-chatbot/)

### Prerequisites
- Completed the RAG lesson (or at least understand the basic idea)
- Comfortable with Python

### What you will practice
- Document loading and chunking
- Embeddings
- Vector search
- Building a simple RAG chain
- Turning it into a usable chat interface

### Tech Stack
- LangChain + Chroma
- `sentence-transformers`
- OpenAI / Groq / Ollama for the LLM
- Gradio for the UI

### Quick Start with Template

```bash
cd templates/03-personal-rag-chatbot
pip install -r requirements.txt

# Put your own .md / .txt files in the docs/ folder
# Choose an LLM provider in app.py
python app.py
```

### Stretch Goals
- Show the source documents with every answer
- Support PDF files
- Add chat memory
- Let the user upload new documents on the fly

### Why this project is valuable
This is one of the most practical projects you can build. Many real-world AI applications are variations of RAG.

---

## Project 4: AI Research Agent

**Goal:** Build an agent that can search the web and produce a useful summary about any topic you give it.

**Estimated time:** 6–12 hours  
**Difficulty:** ★★★☆☆  
**Starter template:** [templates/04-research-agent](../../templates/04-research-agent/)

### Prerequisites
- Basic understanding of agents and tool use
- Completed (or at least read) the Agents lesson

### What you will practice
- Tool calling
- Multi-step reasoning
- Prompt design for agents
- Structured output

### Tech Stack
- LangChain
- DuckDuckGo search (no API key needed)
- OpenAI / Groq / Ollama
- Gradio

### Quick Start with Template

```bash
cd templates/04-research-agent
export OPENAI_API_KEY="your-key"
pip install -r requirements.txt
python app.py
```

### Stretch Goals
- Let the agent ask clarifying questions before researching
- Generate a full Markdown report with sections
- Add a second “critic” agent that reviews the quality of the summary
- Save the results to a file

### Tips
- Start with a very simple ReAct-style agent before trying multi-agent setups.
- Always print the intermediate steps so you can debug what the agent is doing.

---

## Project 5: Resume / Job Description Matcher

**Goal:** Build a tool that compares a resume with a job description and gives useful feedback.

**Estimated time:** 5–9 hours  
**Difficulty:** ★★★☆☆  
**Starter template:** [templates/05-resume-matcher](../../templates/05-resume-matcher/)

### Prerequisites
- Basic Python + embeddings understanding
- Comfortable with prompt engineering

### What you will practice
- Embeddings and similarity
- Prompt engineering
- Structured output
- Practical real-world application

### Tech Stack
- Sentence Transformers
- OpenAI (for feedback generation)
- Gradio

### Quick Start with Template

```bash
cd templates/05-resume-matcher
export OPENAI_API_KEY="your-key"
pip install -r requirements.txt
python app.py
```

### Stretch Goals
- Support PDF resume upload
- Generate a rewritten version of the resume summary
- Compare against multiple job descriptions at once
- Export the feedback as a Markdown or PDF report

---

## General Tips for All Projects

- **Make it work first**, then make it nice.
- Always keep a `requirements.txt`.
- Write a clear README (see the [Portfolio Guide](portfolio.md)).
- Commit often with meaningful messages.
- If you get stuck, simplify the project instead of abandoning it.

### Minimum viable README for each project
```markdown
# Project Name

Short description.

## How to Run
```bash
git clone ...
cd project-name
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## What I Learned
- ...
- ...
```

---

## What to Do After These Projects

Once you have finished 2–3 of the projects above and documented them well:

→ Move to **[Intermediate Projects](intermediate.md)**  
→ Then learn how to present everything properly in the **[Portfolio Guide](portfolio.md)**
