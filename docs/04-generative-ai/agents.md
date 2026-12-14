# AI Agents

AI Agents are one of the most exciting areas in 2026.

An **AI Agent** is a system that can:
- Understand a goal
- Break it into steps
- Use tools (search, code execution, APIs, etc.)
- Decide what to do next
- Keep going until the goal is achieved

Unlike a normal chatbot, an agent can **take actions**.

---

## 1. Agent vs Normal LLM

| Feature            | Normal LLM              | AI Agent                      |
|--------------------|-------------------------|-------------------------------|
| Answers questions  | Yes                     | Yes                           |
| Uses tools         | No                      | Yes                           |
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

## 3. Simple Agent with LangChain

```bash
pip install langchain langchain-openai langchain-community duckduckgo-search
```

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Define the LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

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

---

## 4. Common Agent Architectures

### ReAct (Reason + Act)
The most popular pattern:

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

---

## 5. Useful Tools Agents Can Use

| Tool Type              | Examples                          |
|------------------------|-----------------------------------|
| Search                 | DuckDuckGo, Tavily, Google        |
| Code Interpreter       | Python REPL                       |
| File System            | Read / write files                |
| APIs                   | Weather, stocks, databases        |
| Browser                | Playwright / Selenium             |
| Vector Store (RAG)     | Chroma, FAISS                     |

---

## 6. Popular Frameworks (2026)

| Framework       | Best For                          | Difficulty |
|-----------------|-----------------------------------|------------|
| **LangChain**   | General purpose agents            | Medium     |
| **LangGraph**   | Complex, controllable workflows   | Medium     |
| **LlamaIndex**  | Document / data heavy agents      | Medium     |
| **CrewAI**      | Multi-agent teams                 | Easy       |
| **AutoGen**     | Multi-agent conversations         | Medium     |
| **Semantic Kernel** | Enterprise / Microsoft stack   | Medium     |

---

## 7. Best Practices

- Start simple (one tool + clear goal)
- Always give the agent a clear system prompt
- Limit the number of steps (max_iterations)
- Add memory carefully (too much memory can confuse the agent)
- Log every thought and action while developing
- Use cheaper models (like gpt-4o-mini) for testing

---

## Practice Ideas

1. Build a research agent that can search the web and summarize findings.
2. Create a coding agent that can write and execute Python code.
3. Make a personal assistant agent that can answer questions using your own notes (combine with RAG).

---

## Recommended Resources

- [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)
- [LangChain Agents Documentation](https://python.langchain.com/docs/tutorials/agents/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

---

## Next Step

**→ [Modern Tools](tools.md)**  
or go to **[Beginner Projects](../05-projects/beginner.md)**
