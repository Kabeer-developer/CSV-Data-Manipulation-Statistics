import pandas as pd

data = pd.read_csv("data.csv")

# Convert to numeric (invalid parsing → NaN)
data['Age'] = pd.to_numeric(data['Age'], errors='coerce')
data['Score'] = pd.to_numeric(data['Score'], errors='coerce')

# Fill missing values with mean
data['Age'] = data['Age'].fillna(data['Age'].mean())
data['Score'] = data['Score'].fillna(data['Score'].mean())

print("Cleaned Data:")
print(data)
# Step 3: Compute Statistics
print("\nStatistics:")
print("Average Age:", data['Age'].mean())
print("Median Score:", data['Score'].median())
print("Most common Age:", data['Age'].mode()[0])
print("Score Std Dev:", data['Score'].std())
print("Youngest:", data['Age'].min())
print("Highest Score:", data['Score'].max())
