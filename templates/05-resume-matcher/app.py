"""
Resume / Job Description Matcher - Starter Template
---------------------------------------------------
Compares a resume with a job description and gives structured feedback.

How to run:
1. Set OPENAI_API_KEY (used for the analysis part)
2. pip install -r requirements.txt
3. python app.py
"""

import gradio as gr
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# ------------------------------------------------------------------
# Embedding model (local & free)
# ------------------------------------------------------------------
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# ------------------------------------------------------------------
# LLM for structured feedback
# ------------------------------------------------------------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

feedback_prompt = ChatPromptTemplate.from_template("""
You are an expert career coach and recruiter.

Compare the following resume with the job description.

Resume:
{resume}

Job Description:
{job}

Provide structured feedback in this exact format:

**Match Score:** XX/100

**Strong Matches:**
- ...

**Missing or Weak Areas:**
- ...

**Suggested Improvements:**
- ...

Be specific and actionable. Focus on skills, experience, and keywords.
""")


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def analyze(resume: str, job: str) -> str:
    if not resume.strip() or not job.strip():
        return "Please provide both a resume and a job description."

    # 1. Embedding similarity (quick quantitative score)
    resume_emb = embedder.encode(resume)
    job_emb = embedder.encode(job)
    similarity = cosine_similarity(resume_emb, job_emb)
    similarity_pct = int(similarity * 100)

    # 2. LLM structured feedback
    chain = feedback_prompt | llm
    response = chain.invoke({"resume": resume, "job": job})

    result = (
        f"**Embedding Similarity:** {similarity_pct}%\n\n"
        f"{response.content}"
    )
    return result


# ------------------------------------------------------------------
# Gradio UI
# ------------------------------------------------------------------
with gr.Blocks(title="Resume Matcher") as demo:
    gr.Markdown("# Resume / Job Description Matcher")
    gr.Markdown("Paste a resume and a job description to get a match analysis.")

    with gr.Row():
        resume_input = gr.Textbox(
            lines=12,
            placeholder="Paste the resume text here...",
            label="Resume",
        )
        job_input = gr.Textbox(
            lines=12,
            placeholder="Paste the job description here...",
            label="Job Description",
        )

    analyze_btn = gr.Button("Analyze Match", variant="primary")
    output = gr.Markdown(label="Analysis")

    analyze_btn.click(
        fn=analyze,
        inputs=[resume_input, job_input],
        outputs=output,
    )

if __name__ == "__main__":
    demo.launch()
