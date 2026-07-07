import seaborn as sns
import matplotlib.pyplot as plt

# Load built-in dataset
df = sns.load_dataset("tips")

print(df.head())
print(df.info())
print(df.describe())

plt.figure(figsize=(6,4))
sns.countplot(x="day", data=df)
plt.title("Customers by Day")
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(x="total_bill", y="tip", data=df)
plt.title("Bill vs Tip")
plt.show()

print("EDA Completed Successfully")