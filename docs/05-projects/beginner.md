# Beginner Projects

The best way to learn AI is by building.  
Here are practical beginner-friendly projects you can start right after the core lessons.

---

## Project 1: Sentiment Analysis App

**Goal:** Classify text as positive, negative, or neutral.

**What you will practice:**
- Using Hugging Face pipelines
- Basic NLP
- Simple user input

**Starter Idea:**
```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")

while True:
    text = input("Enter a sentence (or 'quit'): ")
    if text.lower() == "quit":
        break
    result = classifier(text)[0]
    print(f"Label: {result['label']}, Score: {result['score']:.2f}")
```

**Stretch goals:**
- Make a simple Streamlit or Gradio interface
- Support multiple languages

---

## Project 2: Personal Knowledge Chatbot (Simple RAG)

**Goal:** Create a chatbot that answers questions from your own notes or PDFs.

**What you will practice:**
- Document loading
- Chunking
- Embeddings
- Vector search
- RAG chain

**Tech stack suggestion:**
- LangChain + Chroma + `all-MiniLM-L6-v2` + any LLM

---

## Project 3: Image Classifier with Transfer Learning

**Goal:** Fine-tune a pretrained model to classify your own images (cats vs dogs, or any 2–5 classes).

**What you will practice:**
- torchvision
- Transfer learning
- Data augmentation
- Training loop

---

## Project 4: AI Research Agent

**Goal:** Build an agent that can search the web and summarize information about any topic.

**What you will practice:**
- LangChain agents
- Tool usage
- Prompting

---

## Project 5: Resume / Job Description Matcher

**Goal:** Given a resume and a job description, calculate how well they match and suggest improvements.

**What you will practice:**
- Embeddings + similarity
- Prompt engineering
- Text processing

---

## Recommended Project Order

1. Sentiment Analysis (easiest)
2. Image Classifier
3. Simple RAG Chatbot
4. Research Agent
5. Resume Matcher

---

## Tips for Success

- Start very small and make it work first
- Put every project on GitHub
- Write a clear README for each project
- Share what you build (LinkedIn, Twitter, Discord)

---

## Next Step

When you feel comfortable with these, move to:

**→ [Intermediate Projects](intermediate.md)**
