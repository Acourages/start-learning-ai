# Environment Setup for Learning AI

You only need a few tools to start learning AI properly.

## 1. Install Python

Recommended: **Python 3.11 or 3.12**

- Download from [python.org](https://www.python.org/downloads/)
- During installation on Windows, check **"Add Python to PATH"**

Verify:
```bash
python --version
# or
python3 --version
```

## 2. Install a Code Editor

Best free options in 2026:

| Editor | Best for |
|--------|----------|
| **Cursor** | AI-assisted coding (highly recommended) |
| VS Code | Classic, free, huge ecosystem |
| PyCharm Community | More structured |

Download Cursor: [cursor.com](https://cursor.com)

## 3. Create a Virtual Environment

Always work inside a virtual environment.

```bash
# Create
python -m venv ai-env

# Activate (Windows)
ai-env\Scripts\activate

# Activate (Mac/Linux)
source ai-env/bin/activate
```

## 4. Install Essential Libraries

```bash
pip install numpy pandas matplotlib scikit-learn jupyter notebook
```

Later you will add:
- `torch` or `tensorflow`
- `transformers`
- `langchain` / `llama-index`
- etc.

## 5. Git & GitHub

1. Install Git: [git-scm.com](https://git-scm.com)
2. Create a free GitHub account (you already have one if you're reading this)
3. Configure:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

## 6. Optional but Recommended

- **Google Colab** — free GPU for experiments ([colab.research.google.com](https://colab.research.google.com))
- **Kaggle** — datasets + free notebooks
- **Hugging Face** account — models and datasets

---

You're ready.

**Next:** Go to [Python for AI](../01-foundations/python-for-ai.md)
