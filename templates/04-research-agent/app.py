"""
AI Research Agent - Starter Template
------------------------------------
A simple agent that can search the web and summarize a topic.

How to run:
1. Set your OPENAI_API_KEY (or switch to another LLM)
2. pip install -r requirements.txt
3. python app.py
"""

import gradio as gr
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

# ------------------------------------------------------------------
# LLM + Tools
# ------------------------------------------------------------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

search = DuckDuckGoSearchRun()
tools = [search]

# ------------------------------------------------------------------
# Agent prompt
# ------------------------------------------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful research assistant.
When given a topic or question:
1. Search for relevant and recent information
2. Read the results carefully
3. Produce a clear, structured summary with:
   - Key points (bullet list)
   - Important details
   - A short conclusion

Always cite sources when possible.
Be concise but informative."""),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)


def research(topic: str) -> str:
    if not topic.strip():
        return "Please enter a research topic."

    result = agent_executor.invoke({"input": topic})
    return result["output"]


# ------------------------------------------------------------------
# Gradio UI
# ------------------------------------------------------------------
demo = gr.Interface(
    fn=research,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Example: Latest advances in AI agents 2026",
        label="Research Topic",
    ),
    outputs=gr.Textbox(lines=15, label="Research Summary"),
    title="AI Research Agent",
    description="Enter any topic and the agent will search the web and produce a structured summary.",
    examples=[
        ["What are the main benefits of Retrieval-Augmented Generation?"],
        ["Latest trends in open-source LLMs"],
        ["How does fine-tuning differ from RAG?"],
    ],
)

if __name__ == "__main__":
    demo.launch()
