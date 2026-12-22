import pandas as pd

data = pd.read_csv("data/raw_students.csv")

# Give the columns simple names.
data.columns = ["name", "class", "score", "note"]

# Remove extra spaces from text values.
data["name"] = data["name"].str.strip()
data["class"] = data["class"].str.strip()
data["note"] = data["note"].str.strip()

# Convert marks into numbers.
data["score"] = pd.to_numeric(data["score"], errors="coerce")

# Keep rows with marks from 0 to 100.
data = data[data["score"] >= 0]
data = data[data["score"] <= 100]

# Remove repeated records and select columns.
data = data.drop_duplicates()
data = data[["name", "class", "score"]]
data = data.rename(columns={"score": "marks"})

print("CLEANED STUDENT DATA")
print(data.head())

data.to_csv("cleaned_students.csv", index=False)
print("Saved cleaned_students.csv")
