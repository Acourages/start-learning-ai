# NLP & Transformers

Natural Language Processing (NLP) is how computers understand and generate human language.  
In 2026, almost everything important in NLP is built on **Transformers**.

---

## 1. Why Transformers Changed Everything

Before Transformers we used RNNs and LSTMs. They were slow and struggled with long text.

Transformers introduced **Self-Attention**, which allows the model to look at all words at the same time and decide which ones are important.

This made models like BERT, GPT, T5, LLaMA, and all modern LLMs possible.

---

## 2. Core Concept: Self-Attention (Simple Explanation)

Imagine this sentence:

> "The animal didn't cross the street because **it** was too tired."

The word "it" refers to "animal". Self-Attention helps the model figure out these relationships automatically.

---

## 3. Hugging Face Transformers (The Standard Library)

Almost everyone uses the `transformers` library from Hugging Face.

```bash
pip install transformers torch datasets
```

---

## 4. Using a Pretrained Model (Sentiment Analysis)

```python
from transformers import pipeline

# Create a sentiment analysis pipeline
classifier = pipeline("sentiment-analysis")

result = classifier("I love learning AI! This course is amazing.")
print(result)

result2 = classifier("This is the worst experience I've ever had.")
print(result2)
```

---

## 5. Text Generation with GPT-style Models

```python
from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

output = generator(
    "Machine learning is",
    max_length=50,
    num_return_sequences=1
)

print(output[0]["generated_text"])
```

You can replace `"gpt2"` with better open models later (instruction-tuned Llama-class, Qwen, etc. via Hugging Face or Ollama).

---

## 6. Named Entity Recognition (NER)

```python
ner = pipeline("ner", grouped_entities=True)

text = "My name is Arshan and I work at OpenAI in San Francisco."
print(ner(text))
```

---

## 7. How to Fine-tune a Model (High-Level)

Fine-tuning means taking a pretrained model and training it a little more on your own data.

Basic steps:

1. Load a pretrained model and tokenizer
2. Prepare your dataset
3. Tokenize the data
4. Train with `Trainer` (Hugging Face)
5. Evaluate and save

Example structure:

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments

model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)

# ... prepare dataset and tokenize ...

training_args = TrainingArguments(
    output_dir="./results",
    evaluation_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    num_train_epochs=3,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=eval_dataset,
)

trainer.train()
```

---

## 8. Important Models You Should Know (2026)

| Model Type       | Classic Examples              | Modern Examples (2026)              | Best For                      |
|------------------|-------------------------------|-------------------------------------|-------------------------------|
| Encoder only     | BERT, RoBERTa, DistilBERT     | Modern encoder variants             | Classification, NER           |
| Decoder only     | GPT-2, early GPT, LLaMA       | GPT-6.x, Claude 5.x, Gemini 4, Qwen4, DeepSeek V4 | Text generation, agents, chat |
| Encoder-Decoder  | T5, BART                      | Still used for some seq2seq tasks   | Translation, Summarization    |

Most production systems in 2026 use **decoder-only** LLMs (via APIs or open weights) plus techniques like RAG and tool use.

---

## 9. Practice Exercises

1. Use the `pipeline` for sentiment analysis on 5 different sentences.
2. Generate text starting with "The future of artificial intelligence".
3. Try Named Entity Recognition on a news paragraph.
4. Explore the Hugging Face website and find a model for summarization.

---

## Recommended Resources

- [Hugging Face Course](https://huggingface.co/learn) (excellent and free)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) by Jay Alammar
- Sebastian Raschka – LLMs from Scratch

---

## Next Step

Now that you understand Transformers, the most practical skill in 2026 is **RAG**:

**→ [RAG Systems](../04-generative-ai/rag.md)**
