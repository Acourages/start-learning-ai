# Image Classifier with Transfer Learning

Fine-tune a pre-trained ResNet18 on your own image dataset and serve predictions with a simple Gradio UI.

## Project Structure

```
02-image-classifier/
├── app.py              # Gradio demo (uses pre-trained model by default)
├── train.py            # Training script for your own dataset
├── requirements.txt
└── README.md
```

## 1. Prepare Your Data

Organize images like this:

```
data/
├── train/
│   ├── cats/
│   │   ├── cat1.jpg
│   │   └── ...
│   └── dogs/
│       └── ...
└── val/
    ├── cats/
    └── dogs/
```

You only need ~50–100 images per class to get started.

## 2. Train the Model

```bash
pip install -r requirements.txt
python train.py
```

This will:
- Load a pre-trained ResNet18
- Replace the final layer
- Train only the new layer (fast)
- Save the best model as `best_model.pth`

## 3. Run the Demo

```bash
python app.py
```

By default the demo uses the public ImageNet weights.  
After training, update `app.py` to load `best_model.pth` instead.

## What you will learn

- Transfer learning
- Data augmentation
- Basic training loop in PyTorch
- Evaluating a model
- Serving predictions with Gradio

## Stretch Goals

- Unfreeze more layers and fine-tune deeper
- Try EfficientNet or a Vision Transformer
- Add more classes
- Deploy the demo on Hugging Face Spaces
