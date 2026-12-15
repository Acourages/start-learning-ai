# Environment Setup for Learning AI

A good setup removes friction.  
Spend 20–30 minutes here so you can focus on learning instead of fighting tools.

---

## 1. Install Python

**Recommended version:** Python 3.11 or 3.12

- Download from [python.org](https://www.python.org/downloads/)
- On **Windows**: during installation, check the box **"Add Python to PATH"**
- On **Mac**: you can also use Homebrew (`brew install python@3.12`)

Verify the installation:

```bash
python --version
# or
python3 --version
```

You should see something like `Python 3.12.x`.

---

## 2. Choose a Code Editor

| Editor | Best for | Recommendation |
|--------|----------|----------------|
| **Cursor** | AI-assisted coding | Strongly recommended in 2026 |
| VS Code | Classic, free, huge ecosystem | Great alternative |
| PyCharm Community | More structured projects | Good if you prefer JetBrains |

Download Cursor → [cursor.com](https://cursor.com)

> Tip: Cursor is basically VS Code + strong AI features. Most people learning AI in 2026 prefer it.

---

## 3. Create a Virtual Environment (Very Important)

Always work inside a virtual environment. This keeps your projects clean and avoids dependency conflicts.

### Create the environment

```bash
# Navigate to where you want to keep your AI learning projects
mkdir ai-learning
cd ai-learning

# Create virtual environment
python -m venv .venv
```

### Activate it

**Windows (Command Prompt / PowerShell):**
```bash
.venv\Scripts\activate
```

**Mac / Linux:**
```bash
source .venv/bin/activate
```

When the environment is active, you will see `(.venv)` at the beginning of your terminal line.

### Deactivate when finished
```bash
deactivate
```

---

## 4. Install Essential Libraries

With the virtual environment activated, run:

```bash
pip install --upgrade pip
pip install numpy pandas matplotlib scikit-learn jupyter ipykernel
```

These are the core libraries you will use in the first phases:

| Library | Purpose |
|---------|--------|
| `numpy` | Fast numerical computing |
| `pandas` | Working with tables and CSVs |
| `matplotlib` | Basic plotting |
| `scikit-learn` | Classical Machine Learning |
| `jupyter` | Interactive notebooks |

Later you will install more libraries when needed (PyTorch, Transformers, LangChain, etc.).

---

## 5. Recommended Folder Structure

Keep things organized from day one:

```
ai-learning/
├── .venv/                  # virtual environment (never commit this)
├── notebooks/              # Jupyter notebooks for experiments
├── projects/               # Bigger projects
│   ├── sentiment-app/
│   ├── rag-chatbot/
│   └── ...
├── notes/                  # Your personal learning notes
└── README.md
```

You can create this structure with:

```bash
mkdir notebooks projects notes
```

---

## 6. Git & GitHub

You will use Git constantly. Every project should live on GitHub — this becomes your portfolio.

1. Install Git → [git-scm.com](https://git-scm.com)
2. Create a free GitHub account (if you don’t have one)
3. Configure Git:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

### Basic workflow you will use often

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin main
```

---

## 7. Local vs Google Colab

| Situation | Recommendation |
|-----------|----------------|
| Learning Python, Pandas, Scikit-learn | Local is better |
| Training neural networks / using GPU | Google Colab |
| Quick experiments | Colab |
| Building real projects | Local + GitHub |

**Google Colab** → [colab.research.google.com](https://colab.research.google.com)  
Free GPU access (very useful later for Deep Learning).

---

## 8. Optional but Useful Tools

These are not required on day 1, but worth knowing:

- **uv** — much faster alternative to pip (`pip install uv`)
- **Kaggle** — free datasets + notebooks
- **Hugging Face** account — models and datasets
- **Weights & Biases** — experiment tracking (later)

---

## 9. Common Problems & Fixes

### `python` command not found
Try `python3` instead. On some systems you need to use `python3` and `pip3`.

### Permission errors on Windows
Run the terminal as Administrator, or use:
```bash
python -m pip install --user package_name
```

### Virtual environment not activating
Make sure you are in the correct folder and typed the activation command correctly for your OS.

### Package installation is slow
Use:
```bash
pip install package_name -i https://pypi.org/simple
```

---

## 10. Final Checklist

Before moving on, make sure you can do all of these:

- [ ] `python --version` works
- [ ] Virtual environment activates successfully
- [ ] You can run `import numpy` and `import pandas` without errors
- [ ] You have a GitHub account
- [ ] You have Cursor or VS Code installed

---

You're ready.

**Next step →** [Python for AI](../01-foundations/python-for-ai.md)
