import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
deliveries = pd.read_csv("dataset/deliveries.csv")

# Top run scorers
top_runs = deliveries.groupby('batter')['batsman_runs'].sum()

top_runs = top_runs.sort_values(ascending=False).head(10)

# Plot graph
top_runs.plot(kind='bar')

plt.title("Top 10 IPL Run Scorers")
plt.xlabel("Players")
plt.ylabel("Runs")

# Save graph image
plt.savefig("top_run_scorers.png")

# Show graph
plt.show()