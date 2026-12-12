# Neural Networks from Scratch (PyTorch)

Neural Networks are the foundation of modern AI (Deep Learning, LLMs, Computer Vision, etc.).

We will use **PyTorch** — the most popular library for research and production in 2026.

---

## 1. Install PyTorch

```bash
pip install torch torchvision
```

---

## 2. Tensors — The Building Block

Tensors are like NumPy arrays, but they can run on GPU and support automatic differentiation.

```python
import torch

x = torch.tensor([1.0, 2.0, 3.0])
print(x)
print(x.shape)

# Matrix
A = torch.tensor([[1., 2.], [3., 4.]])
print(A @ A)          # matrix multiplication
```

---

## 3. A Simple Neural Network from Scratch

Let's solve a very simple problem: learn the relationship `y = 2x + 1`

```python
import torch
import torch.nn as nn

# Create some fake data
X = torch.linspace(-5, 5, 100).reshape(-1, 1)
y = 2 * X + 1 + torch.randn(100, 1) * 0.3   # add some noise

# Define a simple model
model = nn.Sequential(
    nn.Linear(1, 1)          # one input, one output
)

# Loss function and optimizer
criterion = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

# Training loop
for epoch in range(300):
    # Forward pass
    y_pred = model(X)
    loss = criterion(y_pred, y)

    # Backward pass
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 50 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")

# Check learned parameters
for name, param in model.named_parameters():
    print(name, param.data)
```

You should see the weight close to 2 and bias close to 1.

---

## 4. Building a Real Neural Network (Classification)

```python
import torch
import torch.nn as nn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

# Load and prepare data
iris = load_iris()
X = iris.data.astype(np.float32)
y = iris.target.astype(np.int64)

scaler = StandardScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

X_train = torch.tensor(X_train)
X_test = torch.tensor(X_test)
y_train = torch.tensor(y_train)
y_test = torch.tensor(y_test)

# Define the network
class IrisNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            nn.Linear(16, 16),
            nn.ReLU(),
            nn.Linear(16, 3)       # 3 classes
        )

    def forward(self, x):
        return self.net(x)

model = IrisNet()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# Training
for epoch in range(200):
    model.train()
    outputs = model(X_train)
    loss = criterion(outputs, y_train)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 40 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")

# Evaluation
model.eval()
with torch.no_grad():
    outputs = model(X_test)
    _, predicted = torch.max(outputs, 1)
    accuracy = (predicted == y_test).float().mean()
    print(f"Test Accuracy: {accuracy.item():.4f}")
```

---

## Key Concepts You Just Used

| Concept            | Meaning                                      |
|--------------------|----------------------------------------------|
| `nn.Linear`        | Fully connected layer                        |
| `ReLU`             | Activation function (adds non-linearity)     |
| `CrossEntropyLoss` | Standard loss for classification             |
| `optimizer.step()` | Updates the weights                          |
| `loss.backward()`  | Calculates gradients automatically           |
| `model.eval()`     | Turns off dropout/batchnorm for testing      |

---

## Practice

1. Run the simple `y = 2x + 1` example and change the learning rate.
2. Change the Iris network architecture (add more layers or neurons).
3. Try using `nn.Sigmoid` or `nn.Tanh` instead of `ReLU` and see what happens.

---

## Next Step

**→ [Computer Vision with CNNs](computer-vision.md)**
