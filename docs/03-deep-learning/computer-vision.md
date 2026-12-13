# Computer Vision with CNNs

Computer Vision is how machines understand images and videos.  
The key architecture is the **Convolutional Neural Network (CNN)**.

We will use **PyTorch** + **torchvision**.

---

## 1. Install

```bash
pip install torch torchvision matplotlib
```

---

## 2. What is a Convolution?

A convolution slides a small filter (kernel) over the image to detect patterns like edges, textures, and shapes.

Early layers detect simple things (edges).  
Deeper layers detect complex things (eyes, wheels, faces).

---

## 3. Classic CNN Architecture

A typical CNN looks like this:

```
Input Image
    ↓
Convolution + ReLU + Pooling
    ↓
Convolution + ReLU + Pooling
    ↓
Flatten
    ↓
Fully Connected Layers
    ↓
Output (classes)
```

---

## 4. Simple CNN on CIFAR-10

```python
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
import matplotlib.pyplot as plt

# Data preparation
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
])

trainset = torchvision.datasets.CIFAR10(root="./data", train=True,
                                        download=True, transform=transform)
trainloader = torch.utils.data.DataLoader(trainset, batch_size=64, shuffle=True)

testset = torchvision.datasets.CIFAR10(root="./data", train=False,
                                       download=True, transform=transform)
testloader = torch.utils.data.DataLoader(testset, batch_size=64, shuffle=False)

classes = ("plane", "car", "bird", "cat", "deer",
           "dog", "frog", "horse", "ship", "truck")

# Define a simple CNN
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 8 * 8, 128),
            nn.ReLU(),
            nn.Linear(128, 10)
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x

model = SimpleCNN()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training loop (keep it short for demo)
for epoch in range(3):
    running_loss = 0.0
    for i, (inputs, labels) in enumerate(trainloader):
        optimizer.zero_grad()
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()

        if i % 200 == 199:
            print(f"Epoch {epoch+1}, Batch {i+1}, Loss: {running_loss/200:.3f}")
            running_loss = 0.0

print("Finished Training")
```

---

## 5. Transfer Learning (The Real Way)

In practice we rarely train CNNs from scratch. We use pretrained models.

```python
from torchvision import models

# Load a pretrained ResNet
model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)

# Freeze early layers
for param in model.parameters():
    param.requires_grad = False

# Replace the final layer for our number of classes
num_features = model.fc.in_features
model.fc = nn.Linear(num_features, 10)   # 10 classes example

# Now only the last layer will be trained
```

This is much faster and usually gives better results.

---

## 6. Useful Tips

- Always normalize your images
- Use data augmentation (`RandomHorizontalFlip`, `RandomCrop`, etc.)
- Start with a pretrained model whenever possible
- Monitor both training and validation accuracy

---

## Practice Ideas

1. Run the simple CNN on CIFAR-10 and check accuracy.
2. Replace the model with `resnet18` using transfer learning.
3. Try adding data augmentation and see if results improve.

---

## Next Step

**→ [NLP & Transformers](nlp.md)**
