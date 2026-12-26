# Your First Week Learning AI

This is a realistic, guided plan for absolute beginners.

**Goal of this week:**  
Build momentum and remove friction — not finish the entire roadmap.

**Time commitment:** 1–2 hours per day is enough.  
Missing a day is normal. Just continue the next day.

---

## Before You Start

Create a simple learning log. This will become one of your most valuable habits.

```bash
mkdir ai-learning
cd ai-learning
touch learning-log.md
```

In `learning-log.md` write:

```markdown
# My AI Learning Log

## Week 1

### Day 1
- What I did:
- What felt easy:
- What felt confusing:
- Questions I still have:
```

You will update this every day. It only takes 2–3 minutes.

---

## Day 1 — Setup & Mindset

**Time:** 45–90 minutes  
**Goal:** Remove all technical friction so you can focus on learning tomorrow.

### Tasks

1. Read [How to learn AI effectively](how-to-learn.md) (10 min)
2. Follow the full [Environment Setup](setup.md) guide
3. Confirm these commands work:

```bash
python --version
# or
python3 --version
```

4. Create and activate a virtual environment
5. Install the core libraries:

```bash
pip install numpy pandas matplotlib scikit-learn jupyter ipykernel
```

6. Test that everything works:

```python
import numpy
import pandas
import matplotlib
import sklearn
print("All libraries imported successfully!")
```

7. Create a GitHub account (if you don’t have one)
8. Create the folder structure:

```bash
mkdir notebooks projects notes
```

### Done when
- You can activate your virtual environment
- `import numpy` works without errors
- You have a GitHub account ready

**Write in your learning log** before finishing the day.

---

## Day 2 — Python Basics You’ll Actually Use

**Time:** 60–90 minutes  
**Goal:** Get comfortable with the Python that appears in almost every AI tutorial.

### Tasks

1. Open [Python for AI](../01-foundations/python-for-ai.md)
2. Focus only on these topics today:
   - Variables and basic types
   - Lists and dictionaries
   - `if` statements
   - `for` loops
   - Writing simple functions

3. Create a new file or notebook: `notebooks/day2_python_practice.py` (or `.ipynb`)

### Mini Exercises (Do all three)

**Exercise 1**
```python
# Create a list of 5 numbers and print the average
```

**Exercise 2**
```python
# Create a dictionary of 3 people and their ages.
# Print the name of the oldest person.
```

**Exercise 3**
```python
# Write a function that takes a list of numbers
# and returns only the even numbers
```

### Done when
You can write and run the three exercises without constantly searching basic syntax.

**Tip:** It’s completely normal to look things up. The goal is to reduce how often you need to.

---

## Day 3 — First Contact with Data

**Time:** 60–90 minutes  
**Goal:** Move from pure Python into working with real data.

### Tasks

1. Continue [Python for AI](../01-foundations/python-for-ai.md) if needed
2. Start [Data Handling](../01-foundations/data-handling.md)
3. Learn the basics of:
   - NumPy arrays
   - Creating a simple DataFrame with Pandas

### Mini Exercises

**Exercise 1 – NumPy**
```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print(arr.mean())
print(arr.shape)
```

**Exercise 2 – Pandas**
```python
import pandas as pd

data = {
    "name": ["Alice", "Bob", "Charlie"],
    "score": [85, 92, 78]
}
df = pd.DataFrame(data)
print(df)
print(df["score"].mean())
```

**Exercise 3 – Load a real CSV**
Use any small public dataset (or create a tiny CSV yourself). Then:

```python
df = pd.read_csv("your_file.csv")
print(df.head())
print(df.columns.tolist())
print(df.describe())
```

### Done when
You can load a CSV and inspect it with `.head()`, `.info()`, and `.describe()`.

---

## Day 4 — Explore & Visualize Data

**Time:** 60–90 minutes  
**Goal:** Get comfortable cleaning data and making simple plots.

### Tasks

1. Continue [Data Handling](../01-foundations/data-handling.md)
2. Practice these skills:
   - Selecting columns
   - Filtering rows
   - Handling missing values (`dropna`, `fillna`)
   - Basic plots with Matplotlib

### Mini Project (Important)

Take any small dataset and do the following:

1. Load it
2. Check for missing values
3. Clean it simply
4. Create **at least one useful chart**
5. Write 3 short observations about the data

Save your work in `notebooks/day4_data_exploration.ipynb` (or `.py`).

### Done when
You have one notebook that loads, cleans, and visualizes a dataset + contains a few written insights.

---

## Day 5 — Math Intuition (No Panic Allowed)

**Time:** 45–75 minutes  
**Goal:** Build just enough intuition so future concepts don’t feel scary.

### Tasks

1. Read [Math Essentials](../01-foundations/math-essentials.md)
2. Focus only on intuition — ignore proofs and heavy formulas

Key ideas to understand at a high level:
- What a **vector** is and why we use them
- What a **matrix** roughly represents
- What **probability** means in practice (“80% chance”)
- What a **gradient** roughly means (direction of steepest change)

### Mini Exercise (Do this in your learning log)

Explain in your own simple words:

1. What is a vector?
2. What does “probability of 0.8” actually mean?
3. Why do we care about gradients in machine learning?

There are no wrong answers here. The goal is to make the concepts less abstract.

### Done when
Seeing the words *vector*, *matrix*, or *gradient* no longer makes you freeze.

---

## Day 6 — Put It All Together

**Time:** 60–120 minutes  
**Goal:** Feel the “I can actually do this” moment.

### Tasks

1. Review your notes and notebooks from the week
2. Pick **one** small dataset (Kaggle, sklearn built-in, or any CSV)
3. Do a complete mini analysis:

```text
Load → Clean → Explore → Plot → Write insights
```

4. Put this work on GitHub (even if it’s simple)

Suggested structure for your first repo:

```text
my-first-ai-analysis/
├── notebook.ipynb (or analysis.py)
├── data/ (optional)
└── README.md
```

In the README write 4–6 lines explaining what you did.

### Done when
You have at least one small project on GitHub that shows you working with data.

This is more valuable than you think. Most beginners never publish anything in the first week.

---

## Day 7 — Reflect & Plan Ahead

**Time:** 30–60 minutes  
**Goal:** Solidify the habit and decide what comes next.

### Tasks

1. Open the [Progress Tracker](../progress.md) and check off everything you’ve completed
2. Review the [Roadmap](../roadmap.md)
3. Update your learning log with a full Week 1 reflection:

```markdown
### End of Week 1 Reflection
- What felt surprisingly easy?
- What still feels confusing?
- What am I most curious about now?
- What will I focus on next week?
```

4. Decide your focus for next week (most people should continue Foundations or start Supervised Learning)

### Optional but powerful
Share your progress somewhere public (Twitter/X, LinkedIn, Discord, or even just a GitHub commit message).  
Saying “I finished my first week of learning AI” creates accountability.

---

## After the First Week — You Should Now Have

- [x] A working Python environment
- [x] Basic confidence with Python
- [x] Ability to load, clean, and plot data
- [x] A personal learning log
- [x] At least one small thing published on GitHub
- [x] A clearer picture of the road ahead

**Recommended next step:**  
Finish any remaining parts of the Foundations phase, then move into [Supervised Learning](../02-machine-learning/supervised.md).

---

## If You Fall Behind (This Is Normal)

| Situation | What to do |
|-----------|------------|
| Missed 1–2 days | Just continue from where you left off |
| Feeling overwhelmed | Repeat Day 3–4. Data skills are the foundation |
| Python still feels hard | Spend extra time on Day 2 exercises only |
| No motivation | Do only 25 focused minutes. Momentum returns quickly |

Progress is not linear. Showing up matters more than perfect execution.

---

## Important Mindset Reminders

- You don’t need to understand everything perfectly before moving forward.
- Building small things beats passively watching tutorials.
- Looking things up is part of the job — even senior engineers do it constantly.
- Consistency compounds. One hour a day for a year is transformative.

You’ve started. That’s the hardest part.

See you in Week 2.
