# RAG Systems (Retrieval-Augmented Generation)

RAG is one of the most practical and widely used techniques in modern AI applications.

### The Problem
Large Language Models (LLMs) have two big limitations:
1. They only know information up to their training cutoff date
2. They can hallucinate (make up facts)

### The Solution: RAG
RAG lets the model **look up relevant information** from your own documents before answering.

```
User Question
      ↓
Retrieve relevant documents
      ↓
Put documents + question into the prompt
      ↓
LLM generates an answer based on the documents
```

---

## 1. Core Components of RAG

| Component          | What it does                              | Popular Tools                    |
|--------------------|-------------------------------------------|----------------------------------|
| Document Loader    | Loads your PDFs, websites, text files     | LangChain, LlamaIndex            |
| Text Splitter     | Splits documents into smaller chunks      | RecursiveCharacterTextSplitter   |
| Embedding Model    | Converts text into vectors                | `all-MiniLM-L6-v2`, OpenAI       |
| Vector Database    | Stores and searches embeddings            | Chroma, FAISS, Pinecone, Qdrant  |
| Retriever          | Finds the most relevant chunks            | Similarity search                |
| LLM                | Generates the final answer                | GPT-4o, Claude, Llama 3, etc.    |

---

## 2. Simple RAG Example with LangChain + Chroma

```bash
pip install langchain langchain-community langchain-openai chromadb sentence-transformers
```

```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Load document
loader = TextLoader("my_document.txt")
docs = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
splits = text_splitter.split_documents(docs)

# 3. Create embeddings and store in Chroma
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)

# 4. Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 5. Create the RAG chain
llm = ChatOpenAI(model="gpt-4o-mini")

template = """Answer the question based only on the following context:

{context}

Question: {question}
"""
prompt = ChatPromptTemplate.from_template(template)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 6. Ask a question
response = rag_chain.invoke("What is the main topic of the document?")
print(response)
```

---

## 3. Key Concepts You Must Understand

### Chunking
Bigger chunks = more context but less precise retrieval  
Smaller chunks = more precise but may lose context

Good starting point: `chunk_size=500`, `chunk_overlap=50`

### Embeddings
Embeddings turn text into numbers (vectors) so we can measure similarity.

Popular free embedding model:
- `all-MiniLM-L6-v2` (fast and good)
- `BAAI/bge-small-en-v1.5`

### Vector Search
We store the embeddings in a vector database and find the closest ones to the question.

---

## 4. Improving RAG Quality

| Technique                    | Benefit                              |
|------------------------------|--------------------------------------|
| Better chunking strategy     | Higher quality context               |
| Reranking                    | Better selection of top documents    |
| Hybrid search (keyword + vector) | More robust retrieval             |
| Metadata filtering           | Restrict search to relevant docs     |
| Query rewriting              | Improve the question before search   |

---

## 5. When to Use RAG vs Fine-tuning

| Situation                         | Better Choice     |
|-----------------------------------|-------------------|
| You need up-to-date information   | RAG               |
| You have private / company data   | RAG               |
| You want to reduce hallucinations | RAG               |
| You need the model to learn a new style or skill | Fine-tuning |
| You have very large amounts of domain data | Fine-tuning + RAG |

---

## Practice Project Ideas

1. Build a RAG system over a PDF of a book or documentation
2. Create a chatbot that answers questions about your own notes
3. Make a simple documentation assistant for a GitHub repository

---

## Recommended Resources

- [LangChain RAG Tutorial](https://python.langchain.com/docs/tutorials/rag/)
- [LlamaIndex Getting Started](https://docs.llamaindex.ai)
- [Hugging Face RAG Course](https://huggingface.co/learn)

---

## Next Step

**→ [AI Agents](agents.md)**
