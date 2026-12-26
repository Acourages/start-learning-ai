"""
Personal Knowledge Chatbot (Simple RAG) - Starter Template
----------------------------------------------------------
A chatbot that answers questions using your own documents.

Setup:
1. Put your .md or .txt files in the docs/ folder
2. Choose an LLM provider (see comments below)
3. pip install -r requirements.txt
4. python app.py
"""

import gradio as gr
from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# ------------------------------------------------------------------
# 1. Load and split documents
# ------------------------------------------------------------------
DOCS_DIR = Path("docs")

loader = DirectoryLoader(
    str(DOCS_DIR),
    glob="**/*.{md,txt}",
    loader_cls=TextLoader,
    show_progress=True,
)
documents = loader.load()
print(f"Loaded {len(documents)} document(s)")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)
splits = text_splitter.split_documents(documents)
print(f"Split into {len(splits)} chunks")

# ------------------------------------------------------------------
# 2. Create embeddings + vector store
# ------------------------------------------------------------------
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# ------------------------------------------------------------------
# 3. Choose your LLM
# ------------------------------------------------------------------
# Option A: OpenAI (requires OPENAI_API_KEY env variable)
# from langchain_openai import ChatOpenAI
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Option B: Groq (requires GROQ_API_KEY) – very fast & cheap
# from langchain_groq import ChatGroq
# llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# Option C: Ollama (local – make sure Ollama is running)
from langchain_community.chat_models import ChatOllama
llm = ChatOllama(model="llama3.2", temperature=0)

# ------------------------------------------------------------------
# 4. Build the RAG chain
# ------------------------------------------------------------------
template = """Answer the question based only on the following context.
If the context does not contain the answer, say "I don't know based on the provided documents."

Context:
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


def ask(question: str) -> str:
    if not question.strip():
        return "Please enter a question."
    return rag_chain.invoke(question)


# ------------------------------------------------------------------
# 5. Gradio interface
# ------------------------------------------------------------------
demo = gr.Interface(
    fn=ask,
    inputs=gr.Textbox(lines=2, placeholder="Ask a question about your documents..."),
    outputs="text",
    title="Personal Knowledge Chatbot",
    description="This chatbot answers questions using only the documents in the docs/ folder.",
    examples=[
        ["What is this project about?"],
        ["How does RAG work?"],
        ["What tips are given for better results?"],
    ],
)

if __name__ == "__main__":
    demo.launch()
