# Python for AI

Python is the main language used in Artificial Intelligence and Machine Learning.  
You do **not** need to become a professional software engineer. You need practical fluency so you can use the AI libraries confidently.

---

## What You Actually Need to Know

Focus only on these areas:

1. Variables, data types, and basic operations
2. Conditionals (`if / elif / else`)
3. Loops (`for` and `while`)
4. Functions
5. Lists, Dictionaries, Tuples, and Sets
6. List comprehensions
7. Working with files (especially CSV)
8. Basic classes (just enough to understand libraries)
9. Using external libraries with `import`

Everything else can be learned later when you need it.

---

## 1. Variables and Basic Types

```python
name = "Arshan"          # string
age = 25                # integer
height = 1.78           # float
is_learning_ai = True   # boolean

print(name, age, height, is_learning_ai)
```

### Important types you will use a lot:

| Type      | Example                  | Used for                     |
|-----------|--------------------------|------------------------------|
| `str`     | `"hello"`                | Text                          |
| `int`     | `42`                     | Whole numbers                |
| `float`   | `3.14`                   | Decimal numbers              |
| `bool`    | `True` / `False`         | Conditions                   |
| `list`    | `[1, 2, 3]`              | Ordered collections          |
| `dict`    | `{"name": "Ali"}`        | Key-value data               |
| `None`    | `None`                   | Missing / empty value        |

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

---

## 3. Dictionaries

Dictionaries store data as key → value pairs. Extremely common when working with data.

```python
person = {
    "name": "Sara",
    "age": 28,
    "skills": ["python", "machine learning"]
}

print(person["name"])
print(person.get("city", "Not found"))  # safer way

person["city"] = "Tehran"   # add new key
```

---

## 4. Functions

Functions help you organize code and avoid repetition.

```python
def greet(name):
    return f"Hello, {name}! Welcome to learning AI."

print(greet("Arshan"))


def calculate_mean(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

scores = [85, 90, 78, 92]
print(calculate_mean(scores))
```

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

## 6. Working with Files (CSV is king in AI)

Most real datasets come as CSV files.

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

Later we will use **Pandas** which makes this much easier.

---

## 7. Classes (Basic Understanding)

You don't need to write complex classes yet, but you need to understand them because every AI library uses them.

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

---

## Practice Exercises

Do these before moving on:

1. Create a list of 10 numbers and calculate the average using a function.
2. Create a dictionary of 3 people with their ages and print only the people older than 25.
3. Write a function that takes a list of numbers and returns a new list with only the even numbers (use list comprehension).
4. Create a simple CSV file with 5 rows of fake student data and read it back.

---

## Recommended Free Resources

- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- freeCodeCamp Python course on YouTube (excellent for beginners)
- Practice on [HackerRank](https://www.hackerrank.com/domains/python) or [LeetCode](https://leetcode.com) (easy problems)

---

## Next Step

Once you feel comfortable with the topics above, move to:

**→ [Data Handling with NumPy & Pandas](data-handling.md)**

This is where real AI work begins.
