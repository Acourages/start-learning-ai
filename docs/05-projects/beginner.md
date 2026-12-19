# Beginner Projects

The best way to learn AI is by building.  
These projects are designed to be finished. Start small, make something that works, then improve it.

**Goal of this page:** Help you complete 2–3 solid projects you can put on GitHub.

---

## How to Use This Page

1. Pick **one** project and finish it before starting another.
2. Put every project on GitHub with a clear README.
3. Aim for something that actually runs (even if the UI is basic).
4. After finishing, write 3–5 bullet points about what you learned.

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

### Prerequisites
- Basic Python
- Virtual environment set up
- Hugging Face account (free)

### What you will practice
- Using Hugging Face `pipeline`
- Basic NLP concepts
- Turning a model into a simple interactive tool
- Optional: creating a web UI

### Tech Stack
- `transformers`
- `torch` (or `tensorflow`)
- Optional: `gradio` or `streamlit` for the interface

### Step-by-step

1. **Install the libraries**
   ```bash
   pip install transformers torch gradio
   ```

2. **Create a basic version in the terminal**
   ```python
   from transformers import pipeline

   classifier = pipeline("sentiment-analysis")

   while True:
       text = input("Enter a sentence (or 'quit'): ")
       if text.lower() == "quit":
           break
       result = classifier(text)[0]
       print(f"Label: {result['label']} | Confidence: {result['score']:.2%}")
   ```

3. **Turn it into a simple web app (recommended)**
   ```python
   import gradio as gr
   from transformers import pipeline

   classifier = pipeline("sentiment-analysis")

   def analyze(text):
       result = classifier(text)[0]
       return f"{result['label']} ({result['score']:.1%})"

   demo = gr.Interface(
       fn=analyze,
       inputs=gr.Textbox(lines=3, placeholder="Type something..."),
       outputs="text",
       title="Sentiment Analyzer",
       description="Enter any text and see if it's positive or negative."
   )

   demo.launch()
   ```

4. **Test it** with different sentences (short, long, sarcastic, neutral).

5. **Push to GitHub** with a short README explaining what it does and how to run it.

### Stretch Goals
- Support multiple languages
- Show confidence score with a progress bar
- Let the user choose different models
- Add a history of previous analyses

### What a good README should include
- What the app does
- How to run it locally
- Screenshot of the Gradio interface
- What you learned

---

## Project 2: Image Classifier with Transfer Learning

**Goal:** Fine-tune a pre-trained model to classify your own images (e.g. cats vs dogs, or any 2–5 classes you choose).

**Estimated time:** 4–8 hours  
**Difficulty:** ★★☆☆☆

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
- Optional: `gradio` for a demo interface

### Step-by-step

1. **Choose a dataset**
   - Easy option: use a small subset of cats vs dogs or any simple Kaggle dataset
   - Or collect 50–100 images per class yourself

2. **Organize your data**
   ```
   data/
   ├── train/
   │   ├── class_a/
   │   └── class_b/
   └── val/
       ├── class_a/
       └── class_b/
   ```

3. **Load a pre-trained model** (ResNet18 or MobileNet is a good start) and replace the final layer.

4. **Add data augmentation** (random flips, rotation, color jitter).

5. **Train for a few epochs** and track accuracy on the validation set.

6. **Create a simple prediction function** that takes an image and returns the class + confidence.

7. **Optional but recommended:** Wrap it in a Gradio interface so you can upload images and see predictions.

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

### Prerequisites
- Completed the RAG lesson (or at least understand the basic idea)
- Comfortable with Python

### What you will practice
- Document loading and chunking
- Embeddings
- Vector search
- Building a simple RAG chain
- Turning it into a usable chat interface

### Tech Stack (recommended for beginners)
- LangChain
- Chroma (local vector store)
- `sentence-transformers` (`all-MiniLM-L6-v2`)
- OpenAI / Groq / Ollama for the LLM
- Gradio or Streamlit for the UI

### Step-by-step

1. **Prepare your documents**  
   Put a few Markdown, text, or PDF files in a `docs/` folder.

2. **Load and split the documents**
   ```python
   from langchain_community.document_loaders import DirectoryLoader, TextLoader
   from langchain_text_splitters import RecursiveCharacterTextSplitter

   loader = DirectoryLoader("docs/", glob="**/*.md", loader_cls=TextLoader)
   documents = loader.load()

   text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
   splits = text_splitter.split_documents(documents)
   ```

3. **Create embeddings and store them in Chroma**
   ```python
   from langchain_community.embeddings import HuggingFaceEmbeddings
   from langchain_community.vectorstores import Chroma

   embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
   vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)
   retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
   ```

4. **Build the RAG chain** (see the [RAG lesson](../04-generative-ai/rag.md) for a full example).

5. **Create a simple chat interface** with Gradio or Streamlit.

6. **Test it** with questions that can only be answered from your documents.

### Stretch Goals
- Show the source documents with every answer
- Support PDF files
- Add chat memory (so it remembers previous messages)
- Let the user upload new documents on the fly

### Why this project is valuable
This is one of the most practical projects you can build. Many real-world AI applications are variations of RAG.

---

## Project 4: AI Research Agent

**Goal:** Build an agent that can search the web and produce a useful summary about any topic you give it.

**Estimated time:** 6–12 hours  
**Difficulty:** ★★★☆☆

### Prerequisites
- Basic understanding of agents and tool use
- Completed (or at least read) the Agents lesson

### What you will practice
- Tool calling
- Multi-step reasoning
- Prompt design for agents
- Structured output

### Tech Stack
- LangChain or LangGraph
- A search tool (Tavily, DuckDuckGo, or SerpAPI)
- An LLM (GPT-4o-mini, Claude, Groq, or local via Ollama)
- Optional: Streamlit for a nice interface

### Step-by-step

1. **Choose a search tool** and set up the API key if needed.

2. **Define the tools** the agent can use (at minimum: web search).

3. **Create a simple agent** that can:
   - Take a research question
   - Decide when to search
   - Collect information
   - Produce a clean summary

4. **Add structure** to the final output (for example: key points, sources, conclusion).

5. **Wrap it in a simple interface** so you can type a topic and get a report.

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

### Prerequisites
- Basic Python + embeddings understanding
- Comfortable with prompt engineering

### What you will practice
- Embeddings and similarity
- Prompt engineering
- Structured output (JSON)
- Practical real-world application

### Tech Stack
- Sentence Transformers or OpenAI embeddings
- An LLM for generating suggestions
- Streamlit or Gradio for the interface
- Optional: PDF parsing (`pypdf` or `pdfplumber`)

### Step-by-step

1. **Accept two inputs:** resume text + job description text.

2. **Calculate a similarity score** using embeddings.

3. **Use an LLM** to analyze the match and return structured feedback:
   - Overall match score (0–100)
   - Missing skills / keywords
   - Strong matching points
   - Suggested improvements for the resume

4. **Present the results** in a clean interface.

5. **Test it** with real resumes and job descriptions.

### Example output structure
```text
Match Score: 72/100

Strong matches:
- Experience with Python and data analysis
- Previous work with APIs

Missing or weak areas:
- No mention of cloud experience (AWS/GCP)
- Limited quantifiable achievements

Suggested improvements:
- Add metrics to your bullet points
- Include a short “Skills” section with the missing keywords
```

### Stretch Goals
- Support PDF resume upload
- Generate a rewritten version of the resume summary
- Compare against multiple job descriptions at once
- Export the feedback as a Markdown or PDF report

---

## General Tips for All Projects

- **Make it work first**, then make it nice.
- Always create a `requirements.txt`.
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
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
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
