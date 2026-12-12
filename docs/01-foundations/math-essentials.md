# Math Essentials for AI

You do **not** need to be a math genius to start learning AI.  
You need intuition and the ability to understand what the numbers mean.

This page covers only the math you will actually use.

---

## 1. Linear Algebra (Most Important)

### Vectors

A vector is just a list of numbers.

```python
import numpy as np

v = np.array([2, 5, 3])
print(v)
```

### Matrices

A matrix is a table of numbers (2D array).

```python
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(A.shape)  # (2, 3) → 2 rows, 3 columns
```

### Matrix Multiplication

This is the core operation in neural networks.

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

result = A @ B          # preferred way
# or
result = np.dot(A, B)

print(result)
```

### Why this matters
In neural networks, every layer does something like:

```
output = input_matrix @ weights + bias
```

---

## 2. Statistics & Probability

### Mean, Median, Standard Deviation

```python
data = np.array([10, 12, 15, 18, 20, 22, 25])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Std Dev:", np.std(data))
```

### Probability Basics

- Probability is always between 0 and 1
- `P(A)` = chance that event A happens
- Independent events: `P(A and B) = P(A) * P(B)`

In Machine Learning we often talk about:
- Probability of a class (classification)
- Likelihood of data given a model

---

## 3. Derivatives (Intuition Only)

You don't need to calculate derivatives by hand.  
You only need to understand the idea:

> A derivative tells you how fast something is changing.

In neural networks we use derivatives to know **in which direction** we should change the weights so the model gets better (this is called Gradient Descent).

### Simple example in Python

```python
def f(x):
    return x**2

# Approximate derivative at x=3
x = 3
h = 0.0001
derivative = (f(x + h) - f(x)) / h
print(derivative)  # approximately 6
```

---

## 4. Gradient Descent (The Heart of Learning)

Almost every modern AI model learns using Gradient Descent.

Simple idea:
1. Calculate how wrong the model is (loss)
2. Calculate the gradient (direction of steepest increase of loss)
3. Take a small step in the **opposite** direction
4. Repeat

```python
# Very simple 1D example
x = 10
learning_rate = 0.1

for i in range(20):
    gradient = 2 * x          # derivative of x² is 2x
    x = x - learning_rate * gradient
    print(f"Step {i}: x = {x:.4f}")
```

You will see `x` moving toward 0 (the minimum of x²).

---

## What You Can Skip (for now)

- Heavy proofs
- Advanced calculus
- Eigenvalues / Eigenvectors (learn later when needed)
- Complex probability distributions

---

## Recommended Resources

- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) (best visual explanations)
- [3Blue1Brown - Essence of Calculus](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr)
- Khan Academy (Linear Algebra + Statistics)

---

## Practice

1. Create two matrices and multiply them with NumPy.
2. Calculate mean and standard deviation of a list of numbers.
3. Run the simple gradient descent example and change the learning rate. See what happens.

---

## Next Step

You now have the foundation. Time to start real Machine Learning:

**→ [Supervised Learning](../02-machine-learning/supervised.md)**
