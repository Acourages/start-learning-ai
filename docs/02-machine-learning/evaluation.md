# Model Evaluation & Best Practices

Training a model is easy. Knowing whether it is actually good is the hard part.

---

## 1. Classification Metrics

### Accuracy
```python
from sklearn.metrics import accuracy_score
print(accuracy_score(y_true, y_pred))
```
**Problem:** Accuracy is misleading when classes are imbalanced.

### Confusion Matrix
```python
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

cm = confusion_matrix(y_true, y_pred)
ConfusionMatrixDisplay(cm).plot()
plt.show()
```

### Precision, Recall, F1-Score
```python
from sklearn.metrics import classification_report, precision_score, recall_score, f1_score

print(classification_report(y_true, y_pred))

print("Precision:", precision_score(y_true, y_pred, average="weighted"))
print("Recall:", recall_score(y_true, y_pred, average="weighted"))
print("F1:", f1_score(y_true, y_pred, average="weighted"))
```

| Metric     | Meaning                                      |
|------------|----------------------------------------------|
| Precision  | Of all predicted positives, how many are correct? |
| Recall     | Of all actual positives, how many did we find?   |
| F1-Score   | Balance between Precision and Recall         |

---

## 2. Regression Metrics

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

mae = mean_absolute_error(y_true, y_pred)
mse = mean_squared_error(y_true, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_true, y_pred)

print(f"MAE:  {mae:.3f}")
print(f"RMSE: {rmse:.3f}")
print(f"R²:   {r2:.3f}")
```

- **MAE** → average absolute error (easy to interpret)
- **RMSE** → penalizes large errors more
- **R²** → how much variance the model explains (1.0 is perfect)

---

## 3. Cross-Validation (Very Important)

Instead of one train/test split, we rotate the data.

```python
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(random_state=42)
scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")

print("Scores:", scores)
print("Average:", scores.mean())
print("Std:", scores.std())
```

---

## 4. Overfitting vs Underfitting

| Problem       | Training Score | Test Score | Solution                     |
|---------------|----------------|------------|------------------------------|
| Underfitting  | Low            | Low        | More complex model, more features |
| Good fit      | High           | High       | Ideal                        |
| Overfitting   | Very High      | Low        | Regularization, more data, simpler model |

### How to detect overfitting
- Large gap between training and test performance

---

## 5. Best Practices Checklist

- [ ] Always split data into train and test (or use cross-validation)
- [ ] Never touch the test set until the final evaluation
- [ ] Use the right metric for your problem (not always accuracy)
- [ ] Start with a simple baseline model
- [ ] Try Random Forest early — it is hard to beat
- [ ] Scale your features when using distance-based models (SVM, KNN, Neural Nets)
- [ ] Handle missing values and categorical variables properly
- [ ] Document what you tried

---

## Feature Scaling Example

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)   # important: only transform, not fit
```

---

## Practice

1. Take the Iris example and print a full classification report.
2. Use 5-fold cross-validation on RandomForestClassifier.
3. Train a model and compare training accuracy vs test accuracy.

---

## Next Step

You now have solid classical Machine Learning foundations.

Time to enter Deep Learning:

**→ [Neural Networks from Scratch](../03-deep-learning/neural-networks.md)**
