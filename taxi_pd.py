import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("pickup_clusters01.csv", names=["longitude", "latitude", "cluster"])

# Plot
plt.figure(figsize=(10, 8))

# Create a color map for clusters
unique_clusters = sorted(df['cluster'].unique())
colors = plt.cm.get_cmap('tab20', len(unique_clusters))  # Up to 20 distinct colors

for i, cluster_id in enumerate(unique_clusters):
    cluster_data = df[df['cluster'] == cluster_id]
    plt.scatter(cluster_data['longitude'], cluster_data['latitude'],
                label=f"Cluster {cluster_id}", color=colors(i), s=10, alpha=0.6)

plt.title("KMeans Clusters of Taxi Pickups")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
