import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset("tips")

# Graph 1: Total Bill Distribution
plt.figure(figsize=(6,4))
plt.hist(df["total_bill"], bins=15)
plt.title("Distribution of Total Bill")
plt.xlabel("Total Bill")
plt.ylabel("Frequency")
plt.show()

# Graph 2: Tips by Day
plt.figure(figsize=(6,4))
sns.barplot(x="day", y="tip", data=df)
plt.title("Average Tip by Day")
plt.show()

# Graph 3: Total Bill vs Tip
plt.figure(figsize=(6,4))
sns.scatterplot(x="total_bill", y="tip", data=df)
plt.title("Total Bill vs Tip")
plt.show()

print("Task 3 Completed Successfully")