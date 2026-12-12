# Supervised Learning

Supervised Learning is the most common type of Machine Learning.

**Idea:** We give the model many examples with the correct answer (label). The model learns the pattern so it can predict the answer for new data.

There are two main types:

| Type            | Output                          | Examples                          |
|-----------------|----------------------------------|-----------------------------------|
| **Classification** | Category / Class                | Spam or not, Cat or Dog, Disease or Healthy |
| **Regression**     | Continuous number               | House price, Temperature, Salary  |

---

## 1. The Basic Workflow

Almost every supervised learning project follows these steps:

1. Load the data
2. Explore and clean the data
3. Split into training and test sets
4. Choose a model
5. Train the model
6. Evaluate the model
7. Make predictions on new data

---

## 2. Classification Example (Iris Dataset)

We will use the classic Iris dataset.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load data
iris = load_iris()
X = iris.data          # features
y = iris.target        # labels

# 2. Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Create and train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Make predictions
y_pred = model.predict(X_test)

# 5. Evaluate
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=iris.target_names))
```

---

## 3. Regression Example (Predicting House Prices)

```python
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# Load data
housing = fetch_california_housing()
X = housing.data
y = housing.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"RMSE: {rmse:.3f}")
print(f"R² Score: {r2:.3f}")
```

---

## 4. Important Models You Should Know

### Classification
- Logistic Regression
- Decision Tree
- Random Forest (very strong baseline)
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)
- Gradient Boosting (XGBoost, LightGBM, CatBoost)

### Regression
- Linear Regression
- Ridge / Lasso Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

**Start with Random Forest.** It works well on many problems with almost no tuning.

---

## 5. Train / Test Split & Why It Matters

Never evaluate your model on the same data you trained it on.

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

- `random_state=42` makes the split reproducible.

---

## 6. Practice Exercises

1. Run the Iris classification example and try different models (`LogisticRegression`, `DecisionTreeClassifier`, `KNeighborsClassifier`).
2. Change the `test_size` and see how accuracy changes.
3. Load the California Housing dataset and try RandomForestRegressor instead of LinearRegression.

---

## Next Step

**→ [Unsupervised Learning](unsupervised.md)**

or go deeper into evaluation metrics:

**→ [Model Evaluation](evaluation.md)**
