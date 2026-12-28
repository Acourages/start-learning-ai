# Prompt Engineering

Prompt Engineering is the skill of writing instructions that make Large Language Models (LLMs) give you better answers.

It is still one of the highest-leverage skills in 2026 — but the modern toolkit also includes **structured outputs** and **tool calling**, which are often more reliable than prompt-only tricks.

---

## 1. Basic Principles

### Be Clear and Specific
Bad:
```
Tell me about machine learning.
```

Good:
```
Explain supervised learning vs unsupervised learning in simple terms with one practical example for each. Keep the answer under 200 words.
```

### Give Context + Role
```
You are an experienced machine learning engineer who teaches beginners.
Explain what overfitting is using a simple analogy related to studying for an exam.
```

### Ask for Structure
```
Explain the difference between precision and recall.
Format your answer as:
- Definition of Precision
- Definition of Recall
- When to prioritize each one
- Simple example
```

---

## 2. Powerful Classic Techniques

### Few-Shot Prompting
Give the model a few examples of what you want.

```
Convert the following sentences into JSON.

Sentence: Ali is 28 years old and lives in Tehran.
JSON: {"name": "Ali", "age": 28, "city": "Tehran"}

Sentence: Sara works as a data scientist in Berlin.
JSON: {"name": "Sara", "job": "data scientist", "city": "Berlin"}

Sentence: Reza is a 35-year-old teacher from Isfahan.
JSON:
```

### Chain of Thought (Force the model to think step by step)
```
Solve this problem step by step and show your reasoning.

A model has 92% accuracy on the training set but only 61% on the test set. What is the most likely problem and how would you fix it?
```

### Role + Constraints
```
You are a senior Python developer.
Write a clean function that takes a list of numbers and returns the median.
Requirements:
- Use only the standard library
- Include type hints
- Add a short docstring
- Handle empty list gracefully
```

---

## 3. Structured Outputs (2026 Essential Skill)

Telling the model "reply only in JSON" is **not enough** for production.

Modern providers support **Structured Outputs**: you pass a JSON Schema and the model is constrained to match it.

| Approach | Reliability | When to use |
|----------|-------------|-------------|
| Prompt only ("return JSON") | Medium | Quick experiments |
| JSON mode | High (valid JSON) | When you only need parseable JSON |
| **Structured Outputs + Schema** | Highest | Production apps, agents, extraction |
| Tool / function calling | Highest | When the model should choose actions or return typed args |

### Example: OpenAI-style Structured Output

```python
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",  # or a current GPT-6.x model
    messages=[
        {"role": "system", "content": "Extract structured information from the user text."},
        {"role": "user", "content": "Sara is 29, works as a data scientist in Berlin, and is available for freelance work."}
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "person_info",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": ["integer", "null"]},
                    "job": {"type": ["string", "null"]},
                    "city": {"type": ["string", "null"]},
                    "available_for_freelance": {"type": "boolean"}
                },
                "required": ["name", "age", "job", "city", "available_for_freelance"],
                "additionalProperties": False
            }
        }
    }
)

print(response.choices[0].message.content)
```

**Schema tips that work well in 2026:**
- Use clear field names and short descriptions
- Prefer `enum` for closed sets of values
- Allow `null` for optional fields instead of omitting them
- Set `"additionalProperties": false` when the provider supports strict mode
- Keep nesting shallow (1–2 levels)

> Structured outputs guarantee **shape**. They do **not** guarantee the content is correct — always validate business rules in your own code.

---

## 4. Tool Calling (Function Calling)

Tool calling lets the model request an action with structured arguments instead of only writing text.

Typical flow:

1. You define tools (name + JSON schema for arguments)
2. The model decides whether to call a tool and with which arguments
3. Your code runs the tool
4. You send the result back to the model for the final answer

This is the foundation of modern **agents**.

Simple conceptual example:

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name, e.g. Tehran"}
                },
                "required": ["city"],
                "additionalProperties": False
            }
        }
    }
]

# Pass tools=tools to the chat completions / responses API.
# If the model returns a tool call, execute it in your code, then continue the conversation.
```

**When to use what:**
- Always need one fixed JSON shape → **Structured Outputs**
- Model should decide whether / which action to take → **Tool calling**

---

## 5. Practical Python Example (Basic Chat)

```python
from openai import OpenAI

client = OpenAI()  # needs OPENAI_API_KEY environment variable

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful AI teacher for beginners."},
        {"role": "user", "content": "Explain gradient descent in simple words with an analogy."}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

---

## 6. Common Patterns You Should Master

| Pattern                  | When to use                              |
|--------------------------|------------------------------------------|
| Role prompting           | Specific style or expertise              |
| Few-shot                 | Consistent format or style               |
| Chain of Thought         | Complex reasoning / math / debugging     |
| Step-by-step instructions| Multi-step tasks                         |
| Output format control    | Markdown, tables, etc.                   |
| **Structured Outputs**   | Reliable JSON for apps                   |
| **Tool calling**         | Actions, APIs, agents                    |
| Critique + Improve       | Make the model refine its own answer     |

---

## Practice Exercises

1. Write a prompt that forces the model to output valid JSON only (prompt-only version).
2. Upgrade it to a **structured output** schema with required fields and `null` for missing values.
3. Create a few-shot prompt that classifies customer reviews as Positive / Negative / Neutral.
4. Define a simple tool schema (e.g. `search_docs` or `get_weather`) and think through the full call → execute → respond loop.
5. Ask the model to explain a concept, then ask it to critique its own explanation and improve it.

---

## Recommended Resources

- [DAIR.AI Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)
- Anthropic Prompt Engineering Tutorial
- OpenAI Prompt Engineering + Structured Outputs docs
- Provider docs for tool / function calling (OpenAI, Anthropic, Google)

---

## Next Step

**→ [RAG Systems](rag.md)**
