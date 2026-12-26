# AI Research Agent

A simple agent that searches the web and produces a structured summary about any topic.

## Quick Start

```bash
# 1. Set your API key
export OPENAI_API_KEY="your-key-here"   # Mac / Linux
# set OPENAI_API_KEY=your-key-here      # Windows

# 2. Install & run
pip install -r requirements.txt
python app.py
```

## Project Structure

```
04-research-agent/
├── app.py
├── requirements.txt
└── README.md
```

## What you will learn

- Tool calling
- Simple ReAct-style agents
- Structured research output
- Using LangChain agents

## Stretch Goals

- Add more tools (calculator, Wikipedia, arXiv…)
- Let the agent ask clarifying questions first
- Generate a full Markdown report with sections
- Add a second “critic” agent that reviews the quality
- Switch to LangGraph for more control

## Tips

- Always print intermediate steps (`verbose=True`) while debugging.
- Start simple before adding multi-agent setups.
