import numpy as np
import matplotlib.pyplot as plt

# Reproducibility
np.random.seed(0)

# ---- Create Cluster 1 ----
x1 = np.random.normal(10, 1.5, 30)
y1 = x1 + np.random.normal(0, 1, 30)

# ---- Create Cluster 2 ----
x2 = np.random.normal(25, 1.5, 30)
y2 = x2 + np.random.normal(0, 1, 30)

# ---- Combine clusters ----
x = np.concatenate((x1, x2))
y = np.concatenate((y1, y2))

# ---- Add Outliers ----
x_outliers = np.array([5, 35, 40])
y_outliers = np.array([30, 5, 45])

# ---- Plot ----
plt.figure(figsize=(8,6))

# Plot clusters
plt.scatter(x, y, label="Clusters")

# Plot outliers
plt.scatter(x_outliers, y_outliers, marker='x', s=100, label="Outliers")

# Labels and Title
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Scatter Plot with Clusters, Outliers & Positive Correlation")

# Grid (important for marks)
plt.grid(True)

# Legend
plt.legend()

# Show plot
plt.show()