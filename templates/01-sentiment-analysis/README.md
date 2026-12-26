# Sentiment Analysis App

A simple web app that classifies any text as **positive** or **negative** using a pre-trained Hugging Face model.

## Quick Start

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # Mac / Linux
# .venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Then open the local URL shown in the terminal (usually http://127.0.0.1:7860).

## What you will learn

- Using Hugging Face `pipeline`
- Turning a model into a simple interactive tool with Gradio
- Basic NLP concepts (sentiment classification)

## Stretch Goals

- Show a confidence progress bar
- Support multiple languages
- Let the user choose different models
- Add a history of previous analyses
- Deploy it on Hugging Face Spaces

## Project Structure

```
01-sentiment-analysis/
├── app.py              # Main application
├── requirements.txt    # Dependencies
└── README.md           # This file
```
