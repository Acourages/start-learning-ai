# Data Handling with NumPy & Pandas

In real AI and Machine Learning projects, most of your time is spent cleaning and preparing data.  
**NumPy** and **Pandas** are the two most important libraries for this stage.

**Goal of this page:** Be able to load, clean, explore, and visualize a tabular dataset with confidence.

**Estimated time:** 4–8 days of practice

---

## 1. Install the libraries

```bash
pip install numpy pandas matplotlib
```

---

## 2. NumPy — Fast Numerical Computing

NumPy gives you powerful arrays that are much faster and more convenient than normal Python lists.

```python
import numpy as np

# Create arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])  # 2D array

print(a)
print(b)
print(a.shape)   # (5,)
print(b.shape)   # (2, 3)
```

### Useful NumPy operations

```python
print(a * 2)           # [2 4 6 8 10]
print(a + 10)          # [11 12 13 14 15]
print(np.mean(a))      # 3.0
print(np.sum(a))       # 15
print(np.max(a))       # 5
print(np.std(a))       # standard deviation

# Create arrays quickly
zeros = np.zeros((3, 4))
ones = np.ones((2, 3))
random_array = np.random.rand(3, 3)   # random numbers between 0 and 1
```

### Indexing and Slicing

```python
arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[1:4])        # [20 30 40]
print(arr[::2])        # [10 30 50]  (every second element)
```

**Why NumPy matters:** Under the hood, Pandas, scikit-learn, PyTorch, and many other libraries rely on NumPy-style arrays.

---

## 3. Pandas — Working with Real Data

Pandas is built on top of NumPy and is perfect for tables (like Excel or CSV files).

### Create a DataFrame

```python
import pandas as pd

data = {
    "name": ["Ali", "Sara", "Reza", "Neda"],
    "age": [25, 30, 22, 28],
    "score": [88, 92, 75, 95]
}

df = pd.DataFrame(data)
print(df)
```

### Reading real data from CSV

```python
df = pd.read_csv("students.csv")

print(df.head())          # first 5 rows
print(df.tail())          # last 5 rows
print(df.shape)           # (rows, columns)
print(df.columns)         # column names
print(df.info())          # overview + types + missing values
print(df.describe())      # statistical summary of numeric columns
```

These five methods (`head`, `shape`, `info`, `describe`, `columns`) should become automatic every time you open a new dataset.

---

## 4. Selecting Data

```python
# Select one column
print(df["name"])
print(df.name)            # same thing (when column name is simple)

# Select multiple columns
print(df[["name", "score"]])

# Filter rows
high_scores = df[df["score"] > 90]
print(high_scores)

young_people = df[df["age"] < 26]
print(young_people)

# Combine conditions
result = df[(df["age"] < 30) & (df["score"] > 85)]
print(result)
```

---

## 5. Cleaning Data (Very Important)

Real data is messy. You will spend a lot of time cleaning it.

```python
# Check for missing values
print(df.isnull().sum())

# Drop rows with missing values
df_clean = df.dropna()

# Fill missing values
df["score"] = df["score"].fillna(df["score"].mean())

# Remove duplicate rows
df = df.drop_duplicates()

# Rename columns
df = df.rename(columns={"score": "exam_score"})

# Change data types when needed
# df["age"] = df["age"].astype(int)
```

**Practical rule:** Always inspect missing values and duplicates before training any model.

---

## 6. Basic Feature Creation

```python
# Create a new column
df["score_category"] = df["score"].apply(lambda x: "high" if x >= 90 else "normal")

# Simple binning example
df["age_group"] = pd.cut(df["age"], bins=[0, 25, 35, 100], labels=["young", "mid", "senior"])
```

You will do this kind of feature engineering constantly in classical ML.

---

## 7. Basic Visualization with Matplotlib

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.bar(df["name"], df["score"])
plt.title("Student Scores")
plt.xlabel("Name")
plt.ylabel("Score")
plt.tight_layout()
plt.show()
```

Other useful plots:

```python
# Histogram
plt.hist(df["score"], bins=10)
plt.title("Score Distribution")
plt.show()

# Scatter plot
plt.scatter(df["age"], df["score"])
plt.xlabel("Age")
plt.ylabel("Score")
plt.title("Age vs Score")
plt.show()
```

---

## Practice Project (Do This)

1. Create a CSV file with at least 15–20 rows of fake data (for example: name, age, city, score, hours_studied).
2. Load it with Pandas.
3. Run `head()`, `info()`, and `describe()`.
4. Check and handle missing values.
5. Filter students with score > 85.
6. Create at least one new column.
7. Make two different plots (bar + histogram or scatter).
8. Save the cleaned dataset to a new CSV file.
9. Write 5 short bullet points of insights about the data.

Put this work in a notebook or script and save it on GitHub.

---

## Common Pitfalls

| Pitfall | Better approach |
|---------|------------------|
| Jumping straight into modeling | Always explore and clean first |
| Ignoring missing values | Check `isnull().sum()` every time |
| Using huge print outputs | Prefer `.head()`, `.sample()`, `.describe()` |
| Forgetting to save cleaned data | Write the cleaned version to a new file |
| Only looking at numbers | Also look at distributions with plots |

---

## Done When

You can:
- Load any reasonable CSV with Pandas
- Inspect it quickly (`head`, `info`, `describe`)
- Handle basic missing values and duplicates
- Filter and select data confidently
- Create simple new features
- Make basic plots to understand the data
- Feel ready to feed clean data into a machine learning model

---

## Recommended Next Practice

- Take any dataset from [Kaggle](https://www.kaggle.com/datasets) (start with small, clean ones)
- Repeat the explore → clean → visualize loop
- Try the same operations on 2–3 different datasets until it feels natural

---

## Next Step

Once the practice project feels comfortable:

**→ [Supervised Learning](../02-machine-learning/supervised.md)**

You now have the foundation needed to start classical Machine Learning.

---

**Tip:** Almost every AI tutorial and Kaggle notebook starts with Pandas. Getting fast and comfortable here will make everything that follows significantly easier.
