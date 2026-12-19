# Python for AI

Python is the main language used in AI and Machine Learning.  
You do **not** need to become a professional software engineer. You need practical fluency so you can use AI libraries confidently.

**Goal of this page:** Reach a level where reading and writing common AI code feels comfortable.

**Estimated time:** 3–7 days (depending on your starting point)

---

## What You Actually Need to Know

Focus only on these areas:

1. Variables, data types, and basic operations
2. Conditionals (`if / elif / else`)
3. Loops (`for` and `while`)
4. Functions
5. Lists, Dictionaries, Tuples, and Sets
6. List comprehensions
7. Working with files (especially text/CSV)
8. Basic classes (just enough to understand libraries)
9. Using external libraries with `import`

Everything else can be learned later when you need it.

---

## 1. Variables and Basic Types

```python
name = "Alex"           # string
age = 25                # integer
height = 1.78           # float
is_learning_ai = True   # boolean

print(name, age, height, is_learning_ai)
```

### Types you will use constantly

| Type   | Example             | Used for                |
|--------|---------------------|-------------------------|
| `str`  | `"hello"`           | Text                     |
| `int`  | `42`                | Whole numbers           |
| `float`| `3.14`              | Decimal numbers         |
| `bool` | `True` / `False`    | Conditions              |
| `list` | `[1, 2, 3]`         | Ordered collections     |
| `dict` | `{"name": "Ali"}`   | Key-value data          |
| `None` | `None`              | Missing / empty value   |

---

## 2. Lists (Very Important)

Lists are ordered and mutable.

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[0])      # 10 (first item)
print(numbers[-1])     # 50 (last item)
print(len(numbers))    # 5

numbers.append(60)     # add item
numbers.remove(20)     # remove item
print(numbers)
```

### List Comprehensions (very common in AI code)

```python
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

even_numbers = [x for x in range(20) if x % 2 == 0]
print(even_numbers)
```

You will see list comprehensions everywhere in data processing and model pipelines.

---

## 3. Dictionaries

Dictionaries store data as key → value pairs. Extremely common when working with data and configurations.

```python
person = {
    "name": "Sara",
    "age": 28,
    "skills": ["python", "machine learning"]
}

print(person["name"])
print(person.get("city", "Not found"))  # safer way

person["city"] = "Berlin"   # add / update key
```

---

## 4. Functions

Functions help you organize code and avoid repetition.

```python
def greet(name):
    return f"Hello, {name}! Welcome to learning AI."

print(greet("Alex"))


def calculate_mean(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

scores = [85, 90, 78, 92]
print(calculate_mean(scores))
```

**Good habit:** Write small functions early. It makes your notebooks and scripts much cleaner.

---

## 5. Conditionals and Loops

```python
age = 20

if age >= 18:
    print("Adult")
else:
    print("Minor")


# For loop
for i in range(5):
    print(i)

# Loop over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

---

## 6. Working with Files

Most real datasets start as files (especially CSV).

```python
# Writing a simple CSV
with open("data.csv", "w") as f:
    f.write("name,age,score\n")
    f.write("Ali,25,88\n")
    f.write("Sara,30,92\n")

# Reading it
with open("data.csv", "r") as f:
    content = f.read()
    print(content)
```

Later, **Pandas** will make this much easier. Still, understanding basic file handling is useful.

---

## 7. Classes (Basic Understanding Only)

You don’t need to write complex classes yet, but you need to understand them because every major AI library uses them.

```python
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

s1 = Student("Reza", 75)
print(s1.name)
print(s1.is_passed())
```

When you see code like `model = LogisticRegression()` or `classifier = pipeline(...)`, you are using classes.

---

## 8. Importing Libraries

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
```

This is how almost every AI script starts.

---

## Practice Exercises

Do these before moving on. Type the code yourself — don’t just read it.

1. **Average calculator**  
   Create a list of 10 numbers and write a function that returns the average.

2. **Filter a dictionary**  
   Create a dictionary of 5 people with their ages. Print only the people older than 25.

3. **Even numbers with list comprehension**  
   Write a function that takes a list of numbers and returns only the even numbers using a list comprehension.

4. **Simple CSV round-trip**  
   Create a small CSV with 5 rows of fake student data (name, age, score), write it to a file, then read it back and print it.

5. **Mini challenge**  
   Write a function that takes a list of scores and returns a dictionary with:
   - `"mean"`
   - `"max"`
   - `"min"`
   - `"count"`

---

## Common Beginner Mistakes

| Mistake | Better approach |
|---------|------------------|
| Trying to learn *all* of Python | Focus only on the list above |
| Copy-pasting without typing | Type the examples yourself |
| Skipping functions | Use functions early — it pays off |
| Being afraid of errors | Read the error message; it usually tells you what’s wrong |
| Jumping into libraries too early | Get comfortable with pure Python first |

---

## Done When

You can:
- Write small scripts using lists, dictionaries, functions, and loops without constantly looking everything up
- Read simple Python code and understand what it’s doing
- Create and read a basic CSV file
- Feel ready to start using NumPy and Pandas

---

## Recommended Free Resources

- [Python Official Tutorial](https://docs.python.org/3/tutorial/) (sections 1–5 are enough)
- freeCodeCamp Python course on YouTube (excellent for beginners)
- Practice on [HackerRank](https://www.hackerrank.com/domains/python) or [LeetCode](https://leetcode.com) (easy problems only)

---

## Next Step

Once the exercises feel comfortable:

**→ [Math Essentials for AI](math-essentials.md)**

You only need intuition, not advanced proofs.
