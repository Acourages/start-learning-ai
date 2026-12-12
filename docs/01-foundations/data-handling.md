# Data Handling with NumPy & Pandas

In real AI and Machine Learning projects, most of your time is spent cleaning and preparing data.  
**NumPy** and **Pandas** are the two most important libraries for this.

---

## 1. Install the libraries

```bash
pip install numpy pandas matplotlib
```

---

## 2. NumPy — Fast Numerical Computing

NumPy gives you powerful arrays that are much faster than normal Python lists.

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

Output:
```
   name  age  score
0   Ali   25     88
1  Sara   30     92
2  Reza   22     75
3  Neda   28     95
```

### Reading real data from CSV

```python
# Assume you have a file called students.csv
df = pd.read_csv("students.csv")
print(df.head())          # first 5 rows
print(df.tail())          # last 5 rows
print(df.shape)           # (rows, columns)
print(df.columns)         # column names
print(df.info())          # overview
print(df.describe())      # statistical summary
```

---

## 4. Selecting Data

```python
# Select one column
print(df["name"])
print(df.name)            # same thing

# Select multiple columns
print(df[["name", "score"]])

# Filter rows
high_scores = df[df["score"] > 90]
print(high_scores)

young_people = df[df["age"] < 26]
print(young_people)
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
```

---

## 6. Basic Visualization with Matplotlib

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.bar(df["name"], df["score"])
plt.title("Student Scores")
plt.xlabel("Name")
plt.ylabel("Score")
plt.show()
```

---

## Practice Project

1. Create a CSV file with at least 10 rows of fake student data (name, age, city, score).
2. Load it with Pandas.
3. Show the average score.
4. Find students with score higher than 85.
5. Create a bar chart of the scores.
6. Save the cleaned data into a new CSV file.

---

## Next Step

After you feel comfortable with NumPy and Pandas, go to:

**→ [Math Essentials for AI](math-essentials.md)**

or jump to Machine Learning if you already know basic math.

---

**Tip:** Almost every AI tutorial and Kaggle notebook starts with Pandas. Mastering this library will make everything else much easier.
