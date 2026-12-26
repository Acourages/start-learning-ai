# MLOps & Deployment

Building a model is only half the job.  
**MLOps** is about turning that model into something reliable that other people (or systems) can actually use.

### The Problem
Most tutorials stop at:

```python
model.fit(X_train, y_train)
print(accuracy)
```

In the real world you need:
- A way to serve predictions
- A way to update the model without breaking everything
- Monitoring so you know when it starts performing poorly
- Reproducibility so others can run the same thing

---

## 1. What is MLOps?

MLOps = Machine Learning + DevOps practices.

| Traditional Software | Machine Learning |
|----------------------|------------------|
| Code changes slowly  | Data + models change constantly |
| Tests are deterministic | Model quality drifts over time |
| Deploy once, mostly stable | Need continuous monitoring & retraining |

**Goal of MLOps:** Make the path from notebook → production reliable, repeatable, and observable.

---

## 2. The Simple Path (What You Should Master First)

You don’t need Kubernetes on day one. Start with this practical stack:

```
Trained Model
      ↓
Package it (joblib / pickle / ONNX)
      ↓
Create an API (FastAPI)
      ↓
Add a simple UI (Gradio or Streamlit) — optional
      ↓
Put it in a Docker container
      ↓
Deploy somewhere (Hugging Face Spaces, Railway, Render, etc.)
```

---

## 3. Packaging Your Model

### Option A: joblib / pickle (simplest)

```python
import joblib

# Save
joblib.dump(model, "model.joblib")

# Load later
model = joblib.load("model.joblib")
prediction = model.predict(X_new)
```

Works great for scikit-learn, XGBoost, LightGBM, etc.

### Option B: ONNX (better for production)

ONNX lets you run the same model across different frameworks and languages.

```bash
pip install skl2onnx onnxruntime
```

```python
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

initial_type = [('float_input', FloatTensorType([None, X_train.shape[1]]))]
onnx_model = convert_sklearn(model, initial_types=initial_type)

with open("model.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())
```

---

## 4. Serving with FastAPI (Most Important Skill)

```bash
pip install fastapi uvicorn pydantic
```

```python
# app.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="My ML Model API")
model = joblib.load("model.joblib")

class PredictionRequest(BaseModel):
    features: list[float]

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(request: PredictionRequest):
    X = np.array(request.features).reshape(1, -1)
    prediction = model.predict(X)[0]
    return {"prediction": float(prediction)}
```

Run it:

```bash
uvicorn app:app --reload
```

Test with:

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
```

---

## 5. Quick UI with Gradio (Great for Demos)

```bash
pip install gradio
```

```python
import gradio as gr
import joblib
import numpy as np

model = joblib.load("model.joblib")

def predict(*features):
    X = np.array(features).reshape(1, -1)
    pred = model.predict(X)[0]
    return float(pred)

demo = gr.Interface(
    fn=predict,
    inputs=[gr.Number(label=f"Feature {i}") for i in range(4)],
    outputs="number",
    title="My Model Demo"
)

demo.launch()
```

Gradio is perfect for Hugging Face Spaces and quick demos.

---

## 6. Docker Basics for ML

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

`requirements.txt` example:

```
fastapi
uvicorn
joblib
scikit-learn
numpy
pydantic
```

Build & run:

```bash
docker build -t my-ml-api .
docker run -p 8000:8000 my-ml-api
```

---

## 7. Where to Deploy (2026 Options)

| Platform              | Best for                        | Difficulty | Cost          |
|-----------------------|---------------------------------|------------|---------------|
| **Hugging Face Spaces** | Demos, Gradio/Streamlit apps   | Very easy  | Free tier     |
| **Railway** / **Render** | FastAPI apps                   | Easy       | Free / cheap  |
| **Fly.io**            | Lightweight containers          | Easy       | Free tier     |
| **Modal**             | Serverless GPU inference        | Medium     | Pay-as-you-go |
| **AWS / GCP / Azure** | Serious production              | Harder     | Variable      |

**Recommendation for beginners:**  
Start with **Hugging Face Spaces** (Gradio) or **Railway** (FastAPI).

---

## 8. Monitoring & Drift (The Part Most People Skip)

Once the model is live you need to watch:

- **Prediction volume** — is it being used?
- **Latency** — how long does each request take?
- **Error rate**
- **Data drift** — are incoming features changing?
- **Concept drift** — is the relationship between features and target changing?

Simple starting point:
- Log every request + prediction
- Track basic metrics (mean of features, prediction distribution)
- Set alerts when things look weird

Tools to explore later: Evidently AI, WhyLabs, Arize, Prometheus + Grafana.

---

## 9. Basic CI/CD for ML

A minimal useful pipeline:

1. Code is pushed to GitHub
2. Tests run (unit tests + simple model checks)
3. Model is retrained or validated (optional)
4. New Docker image is built
5. Deployed to staging → production

You can start extremely simple with GitHub Actions:

```yaml
# .github/workflows/deploy.yml
name: Deploy
on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build and push
        run: echo "Add your deploy commands here"
```

---

## 10. Best Practices Checklist

- [ ] Always version your models (not just the code)
- [ ] Keep training and inference code as similar as possible
- [ ] Log the model version with every prediction
- [ ] Never hard-code secrets — use environment variables
- [ ] Test the API with realistic inputs before deploying
- [ ] Have a simple way to roll back to a previous model
- [ ] Document how to run the service locally

---

## Practice Project Ideas

1. Take any model you already trained → wrap it in FastAPI → deploy to Railway or Render
2. Create a Gradio demo of a computer vision or NLP model and put it on Hugging Face Spaces
3. Dockerize a simple RAG or agent and deploy it
4. Add basic request logging to your API

---

## Recommended Resources

- [Made With ML](https://madewithml.com/) — Excellent practical MLOps course
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- [Hugging Face Deployment Docs](https://huggingface.co/docs/hub/spaces)
- [FastAPI Official Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [MLOps Zoomcamp (DataTalks.Club)](https://github.com/DataTalksClub/mlops-zoomcamp)

---

## Next Step

Go back to the [Projects](../05-projects/beginner.md) section and start deploying the things you’ve already built.

Or continue improving your [Portfolio](../05-projects/portfolio.md) by adding live demos.
