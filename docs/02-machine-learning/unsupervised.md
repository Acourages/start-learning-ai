# Unsupervised Learning

In Unsupervised Learning, we do **not** have labels.  
The model tries to find hidden patterns in the data by itself.

Main use cases:
- Clustering (grouping similar items)
- Dimensionality Reduction
- Anomaly Detection

---

## 1. Clustering with K-Means

K-Means is the most popular clustering algorithm.

```python
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Create sample data
X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=42)

# Train K-Means
kmeans = KMeans(n_clusters=4, random_state=42)
kmeans.fit(X)

# Get cluster labels
labels = kmeans.labels_
centers = kmeans.cluster_centers_

# Plot
plt.figure(figsize=(8, 6))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=50)
plt.scatter(centers[:, 0], centers[:, 1], c="red", s=200, marker="X")
plt.title("K-Means Clustering")
plt.show()
```

### How to choose the number of clusters (Elbow Method)

```python
inertias = []
K_range = range(1, 11)

for k in K_range:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X)
    inertias.append(km.inertia_)

plt.plot(K_range, inertias, marker="o")
plt.xlabel("Number of clusters")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.show()
```

---

## 2. Dimensionality Reduction with PCA

PCA reduces the number of features while keeping as much information as possible. Very useful for visualization and speeding up models.

```python
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
import pandas as pd

iris = load_iris()
X = iris.data
y = iris.target

# Reduce 4 features → 2 features
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print("Explained variance ratio:", pca.explained_variance_ratio_)

# Plot
plt.figure(figsize=(8, 6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap="viridis")
plt.xlabel("First Principal Component")
plt.ylabel("Second Principal Component")
plt.title("PCA on Iris Dataset")
plt.show()
```

---

## 3. Other Useful Algorithms

| Algorithm              | Use Case                        |
|------------------------|---------------------------------|
| K-Means                | General clustering              |
| DBSCAN                 | Clustering with noise / outliers|
| Hierarchical Clustering| When you want a tree of clusters|
| PCA                    | Dimensionality reduction        |
| t-SNE / UMAP           | Beautiful 2D visualizations     |
| Isolation Forest       | Anomaly detection               |

---

## Practice Exercises

1. Run the K-Means example and try different numbers of clusters.
2. Apply PCA on the Iris dataset and plot it.
3. Try DBSCAN on the same blob data and compare with K-Means.

```python
from sklearn.cluster import DBSCAN

dbscan = DBSCAN(eps=0.5, min_samples=5)
labels = dbscan.fit_predict(X)
```

---

## Next Step

**→ [Model Evaluation & Best Practices](evaluation.md)**
