# Resume / Job Description Matcher

A practical tool that compares a resume with a job description and gives structured feedback.

## Quick Start

```bash
# 1. Set your API key
export OPENAI_API_KEY="your-key-here"

# 2. Install & run
pip install -r requirements.txt
python app.py
```

## Project Structure

```
05-resume-matcher/
├── app.py
├── requirements.txt
└── README.md
```

## What you will learn

- Using embeddings for similarity
- Prompt engineering for structured output
- Building a practical real-world tool
- Combining quantitative + qualitative analysis

## Stretch Goals

- Support PDF resume upload (`pypdf` or `pdfplumber`)
- Generate a rewritten version of the resume summary
- Compare against multiple job descriptions at once
- Export the feedback as Markdown or PDF
- Add a skills gap visualization

## Tips

- The embedding similarity gives a quick quantitative score.
- The LLM provides the actionable qualitative feedback.
- Test with real resumes and job posts for best results.
