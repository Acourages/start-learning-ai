# Math Essentials for AI

You do **not** need to be a math genius to start learning AI.  
You need intuition and the ability to understand what the numbers mean.

This page covers only the math you will actually use in the beginning.

**Goal:** Stop feeling lost when you see the words *vector*, *matrix*, *probability*, or *gradient*.

**Estimated time:** 2–4 days (can be studied in parallel with Data Handling)

---

## Mindset

- Focus on **intuition**, not proofs.
- Use code to experiment — seeing the numbers move is more valuable than memorizing formulas.
- You can go deeper later when a specific topic requires it.

---

## 1. Linear Algebra (Most Important)

### Vectors

A vector is just a list of numbers. In AI, almost everything becomes vectors.

```python
import numpy as np

v = np.array([2, 5, 3])
print(v)
print(v.shape)   # (3,)
```

**Intuition:** A vector can represent a data point, a word embedding, a set of features, or model weights.

### Matrices

A matrix is a table of numbers (2D array).

```python
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(A.shape)  # (2, 3) → 2 rows, 3 columns
```

**Intuition:** Datasets are often matrices (rows = examples, columns = features). Neural network weights are also matrices.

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
In neural networks, every layer roughly does:

```text
output = input_matrix @ weights + bias
```

You don’t need to master all of linear algebra. You need to be comfortable with the idea that data and weights are matrices that get multiplied.

---

## 2. Statistics & Probability

### Mean, Median, Standard Deviation

```python
data = np.array([10, 12, 15, 18, 20, 22, 25])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Std Dev:", np.std(data))
```

**Intuition:**
- Mean → typical value
- Median → middle value (more robust to outliers)
- Standard deviation → how spread out the data is

### Probability Basics

- Probability is always between 0 and 1
- `P(A)` = chance that event A happens
- Independent events: `P(A and B) = P(A) * P(B)`

In Machine Learning we often talk about:
- Probability of a class (classification)
- How likely the data is under a model

**Practical view:** When a model says “probability 0.87 that this email is spam,” it is giving you a confidence score between 0 and 1.

---

## 3. Derivatives (Intuition Only)

You don’t need to calculate derivatives by hand.  
You only need to understand the idea:

> A derivative tells you how fast something is changing.

In neural networks we use derivatives to know **in which direction** we should change the weights so the model gets better. This is the foundation of Gradient Descent.

### Simple numerical example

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

Almost every modern AI model learns using some form of Gradient Descent.

**Simple idea:**
1. Calculate how wrong the model is (loss)
2. Calculate the gradient (direction of steepest increase of the loss)
3. Take a small step in the **opposite** direction
4. Repeat

```python
# Very simple 1D example
x = 10.0
learning_rate = 0.1

for i in range(20):
    gradient = 2 * x          # derivative of x² is 2x
    x = x - learning_rate * gradient
    print(f"Step {i}: x = {x:.4f}")
```

You will see `x` moving toward 0 (the minimum of x²).

**Try this:** Change the learning rate to 0.01 and to 0.5. Observe what happens. This single experiment builds a lot of intuition.

---

## What You Can Skip (for now)

- Heavy proofs
- Advanced calculus
- Eigenvalues / Eigenvectors (learn later when needed)
- Complex probability distributions
- Formal mathematical notation beyond the basics

---

## Practice Exercises

1. Create two matrices with NumPy and multiply them. Print the result and the shape.
2. Calculate mean, median, and standard deviation of a list of numbers.
3. Run the simple gradient descent example. Then change the learning rate and observe the behavior.
4. In your own words, write 2–3 sentences explaining:
   - What a vector is in AI
   - What a gradient tells you
   - Why we subtract the gradient (instead of adding it)

---

## Done When

You can:
- Create vectors and matrices with NumPy and multiply them
- Explain at a high level what mean, variance/std, and probability represent
- Explain what a gradient is and why Gradient Descent moves in the opposite direction
- No longer feel completely lost when these terms appear in tutorials

---

## Recommended Resources

- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) (best visual explanations)
- [3Blue1Brown - Essence of Calculus](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr)
- Khan Academy (Linear Algebra + Statistics) — good for filling gaps

---

## Next Step

Continue to practical data work:

**→ [Data Handling with NumPy & Pandas](data-handling.md)**

After that, you’ll be ready for classical Machine Learning.
