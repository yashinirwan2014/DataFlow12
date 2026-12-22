import pandas as pd

data = pd.read_csv("data/raw_students.csv")

print("FIRST FIVE RECORDS")
print(data.head())

print("\nAVAILABLE COLUMNS")
print(data.columns)

# Rename a column.
data = data.rename(columns={"score": "marks"})

# Select the required columns.
data = data[["name", "class", "marks"]]

print("\nUPDATED DATA")
print(data)

# Save the DataFrame in a new CSV file.
data.to_csv("cleaned_students.csv", index=False)
print("\nSaved cleaned_students.csv")
