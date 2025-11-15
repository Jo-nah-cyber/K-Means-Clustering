import matplotlib.pyplot as plt
from kmeans.kmeans import k_means

# Data points
points = [
    [1, 2],
    [2, 1],
    [3, 1],
    [5, 4],
    [5, 5],
    [6, 5],
    [10, 8],
    [7, 9],
    [11, 5],
    [14, 9],
    [14, 14],
]

# Run K-Means clustering
results = k_means(points, 3)

# Separate points by cluster
clusters = {}
for cluster_id, point in results:
    if cluster_id not in clusters:
        clusters[cluster_id] = []
    clusters[cluster_id].append(point)

# Define colors for each cluster
colors = ['red', 'blue', 'green', 'orange', 'purple']

# Create the plot
plt.figure(figsize=(10, 8))

for cluster_id, cluster_points in clusters.items():
    x_coords = [p[0] for p in cluster_points]
    y_coords = [p[1] for p in cluster_points]
    plt.scatter(x_coords, y_coords, c=colors[cluster_id], 
                label=f'Cluster {cluster_id}', s=100, alpha=0.7, edgecolors='black')

plt.xlabel('X Coordinate', fontsize=12)
plt.ylabel('Y Coordinate', fontsize=12)
plt.title('K-Means Clustering (k=3)', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the plot
plt.savefig('kmeans_visualization.png', dpi=300, bbox_inches='tight')
print("Visualization saved as 'kmeans_visualization.png'")

# Show the plot
plt.show()
