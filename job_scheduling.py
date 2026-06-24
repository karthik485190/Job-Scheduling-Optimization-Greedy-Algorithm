import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"D:\MiniProject\Job-Scheduling-Optimization-Greedy-Algorithm\Dataset\jobs.csv")

print("===== Job Dataset =====")
print(df)

jobs = []

for _, row in df.iterrows():
    jobs.append((row["JobID"], row["Deadline"], row["Profit"]))

jobs.sort(key=lambda x: x[2], reverse=True)

max_deadline = max(job[1] for job in jobs)

slots = [None] * max_deadline
total_profit = 0

for job_id, deadline, profit in jobs:
    for i in range(min(deadline, max_deadline) - 1, -1, -1):
        if slots[i] is None:
            slots[i] = job_id
            total_profit += profit
            break

print("\n===== Scheduled Jobs =====")
for i, job in enumerate(slots):
    print(f"Slot {i+1}: {job}")

print("\n===== Total Profit =====")
print(total_profit)

# Graph
plt.bar(df["JobID"], df["Profit"])
plt.title("Job Profit Analysis")
plt.xlabel("Job ID")
plt.ylabel("Profit")
plt.show()