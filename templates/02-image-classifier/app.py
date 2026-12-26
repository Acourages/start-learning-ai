"""
Image Classifier - Starter Template (Demo UI)
---------------------------------------------
This is a simple Gradio demo that uses a pre-trained ResNet model
to classify images into ImageNet classes.

For the full project you should:
1. Collect your own dataset
2. Fine-tune the model (see train.py)
3. Replace the model loading code below with your fine-tuned weights

How to run the demo:
    pip install -r requirements.txt
    python app.py
"""

import gradio as gr
import torch
from torchvision import models, transforms
from PIL import Image

# ------------------------------------------------------------------
# Load a pre-trained model (for demo purposes)
# Later you will replace this with your own fine-tuned model
# ------------------------------------------------------------------
weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)
model.eval()

preprocess = weights.transforms()
categories = weights.meta["categories"]


def predict(image: Image.Image) -> dict:
    """Predict the class of an uploaded image."""
    if image is None:
        return {"error": "Please upload an image."}

    img_tensor = preprocess(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)

    # Get top 5 predictions
    top5_prob, top5_idx = torch.topk(probabilities, 5)

    results = {
        categories[idx]: float(prob)
        for prob, idx in zip(top5_prob, top5_idx)
    }
    return results


demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=gr.Label(num_top_classes=5, label="Predictions"),
    title="Image Classifier (ResNet18)",
    description=(
        "Upload an image and the model will predict what it is. "
        "This demo uses a pre-trained ResNet18. "
        "In the full project you will fine-tune it on your own classes."
    ),
)

if __name__ == "__main__":
    demo.launch()
