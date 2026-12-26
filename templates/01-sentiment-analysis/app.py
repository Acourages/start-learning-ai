"""
Sentiment Analysis App - Starter Template
-----------------------------------------
A simple Gradio app that classifies text as positive or negative.

How to run:
1. pip install -r requirements.txt
2. python app.py
"""

import gradio as gr
from transformers import pipeline

# Load a pre-trained sentiment analysis model
# The first time this runs it will download the model (~250MB)
classifier = pipeline("sentiment-analysis")


def analyze_sentiment(text: str) -> str:
    """Analyze the sentiment of the given text."""
    if not text.strip():
        return "Please enter some text."

    result = classifier(text)[0]
    label = result["label"]
    score = result["score"]

    emoji = "😊" if label == "POSITIVE" else "😞"
    return f"{emoji} {label} ({score:.1%} confidence)"


# Create the Gradio interface
demo = gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(
        lines=4,
        placeholder="Type a sentence here...\nExample: I really love this product!",
        label="Text",
    ),
    outputs=gr.Textbox(label="Result"),
    title="Sentiment Analyzer",
    description="Enter any text and see whether it is positive or negative.",
    examples=[
        ["I absolutely love this!"],
        ["This is the worst experience I've ever had."],
        ["The weather is okay today."],
        ["I'm so excited for the weekend!"],
    ],
)

if __name__ == "__main__":
    demo.launch()
