# Prompt Engineering

Prompt Engineering is the skill of writing instructions that make Large Language Models (LLMs) give you better answers.

It is one of the highest-leverage skills you can learn in 2026.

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

## 2. Powerful Techniques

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

## 3. Practical Python Example (Using OpenAI API)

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

## 4. Common Patterns You Should Master

| Pattern                  | When to use                              |
|--------------------------|------------------------------------------|
| Role prompting           | You want a specific style or expertise   |
| Few-shot                 | You want consistent format or style      |
| Chain of Thought         | Complex reasoning / math / debugging     |
| Step-by-step instructions| Multi-step tasks                         |
| Output format control    | You need JSON, Markdown, tables, etc.    |
| Critique + Improve       | Make the model refine its own answer     |

---

## Practice Exercises

1. Write a prompt that forces the model to output valid JSON only.
2. Create a few-shot prompt that classifies customer reviews as Positive / Negative / Neutral.
3. Ask the model to explain a concept, then ask it to critique its own explanation and improve it.

---

## Recommended Resources

- [DAIR.AI Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)
- Anthropic Prompt Engineering Tutorial
- OpenAI Prompt Engineering Guide

---

## Next Step

**→ [RAG Systems](rag.md)**
