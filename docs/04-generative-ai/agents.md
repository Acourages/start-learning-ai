# AI Agents

AI Agents are one of the most practical and exciting areas in late 2026.

An **AI Agent** is a system that can:
- Understand a goal
- Break it into steps
- Use tools (search, code execution, APIs, MCP servers, etc.)
- Decide what to do next
- Keep going until the goal is achieved

Unlike a normal chatbot, an agent can **take actions**.

---

## 1. Agent vs Normal LLM

| Feature            | Normal LLM              | AI Agent                      |
|--------------------|-------------------------|-------------------------------|
| Answers questions  | Yes                     | Yes                           |
| Uses tools         | Limited / none          | Yes                           |
| Multi-step planning| Limited                 | Strong                        |
| Memory             | Usually short           | Can have short + long memory  |
| Autonomy           | Low                     | High                          |

---

## 2. Core Components of an Agent

1. **LLM** (the brain)
2. **Tools** (what the agent can use)
3. **Memory** (what it remembers)
4. **Planning / Reasoning** (how it decides the next step)
5. **Loop** (think → act → observe → repeat)

---

## 3. Simple Agent with LangChain / LangGraph style

```bash
pip install langchain langchain-openai langchain-community duckduckgo-search
```

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Define the LLM (use a capable mid/high model)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)  # or newer GPT-6.x / Claude via providers

# 2. Define tools
search = DuckDuckGoSearchRun()
tools = [search]

# 3. Create the prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful research assistant. Use tools when needed."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 4. Create the agent
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 5. Run the agent
result = agent_executor.invoke({
    "input": "What are the latest developments in AI agents in 2026?"
})

print(result["output"])
```

> For production or multi-step workflows, prefer **LangGraph** — it gives you explicit control over state and the agent loop.

---

## 4. Common Agent Architectures

### ReAct (Reason + Act)
The classic pattern:

```
Thought: I need to find information about X
Action: search
Action Input: "latest AI agents 2026"
Observation: [search results]
Thought: Now I have enough information
Final Answer: ...
```

### Plan-and-Execute
1. Create a full plan first
2. Execute each step one by one

### Multi-Agent Systems
Multiple specialized agents that collaborate (researcher, coder, critic, etc.).  
**CrewAI** is excellent for this style.

---

## 5. Useful Tools Agents Can Use

| Tool Type              | Examples                          |
|------------------------|-----------------------------------|
| Search                 | DuckDuckGo, Tavily, Google, web search APIs |
| Code Interpreter       | Python REPL                       |
| File System            | Read / write files                |
| APIs                   | Weather, stocks, databases        |
| Browser                | Playwright / Selenium             |
| Vector Store (RAG)     | Chroma, FAISS, Qdrant             |
| MCP servers            | Model Context Protocol tools      |

---

## 6. Popular Frameworks (Late 2026)

| Framework                  | Best For                          | Difficulty | Notes |
|----------------------------|-----------------------------------|------------|-------|
| **LangGraph**              | Complex, controllable workflows   | Medium     | Current leader for serious agents |
| **LangChain**              | General purpose / quick start     | Medium     | Great with LangGraph |
| **CrewAI**                 | Multi-agent teams with roles      | Easy–Medium| Very popular for teams of agents |
| **LlamaIndex**             | Document / data heavy agents      | Medium     | |
| **Microsoft Agent Framework** | Enterprise / successor stack   | Medium     | Replaces AutoGen + Semantic Kernel |
| **Pydantic AI**            | Typed, lightweight agents         | Medium     | Rising |
| **OpenAI / Claude Agent SDKs** | Provider-native agents         | Medium     | Official options |

> **Note:** AutoGen was archived by Microsoft in late 2026. New projects should use **Microsoft Agent Framework** instead.

---

## 7. Best Practices

- Start simple (one tool + clear goal)
- Always give the agent a clear system prompt
- Limit the number of steps (max_iterations / recursion limits)
- Add memory carefully (too much memory can confuse the agent)
- Log every thought and action while developing (LangSmith is excellent)
- Use cheaper / faster models for testing, stronger models for production agent runs
- Prefer stronger models (Claude Opus/Fable, GPT-6.x) when the agent must plan reliably

---

## Practice Ideas

1. Build a research agent that can search the web and summarize findings.
2. Create a coding agent that can write and execute Python code.
3. Make a personal assistant agent that can answer questions using your own notes (combine with RAG).
4. Try a small multi-agent crew with CrewAI (researcher + writer).

---

## Recommended Resources

- [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Agents Documentation](https://python.langchain.com/docs/tutorials/agents/)
- CrewAI documentation
- Hugging Face Agents Course

---

## Next Step

**→ [Modern Tools](tools.md)**  
or go to **[Beginner Projects](../05-projects/beginner.md)**
