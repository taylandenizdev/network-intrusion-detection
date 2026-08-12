import pandas as pd
from pathlib import Path

test_csv_path = Path(__file__).resolve().parent.parent / "data/processed/test.csv"
train_csv_path = Path(__file__).resolve().parent.parent / "data/processed/train.csv"

test_df = pd.read_csv(test_csv_path)
train_df = pd.read_csv(train_csv_path)

test_df["label"] = test_df["label"].str.lower()
test_df["target"] = test_df["label"].map({"normal": "Normal"}).fillna("Attack")
print(test_df["target"].value_counts())

train_df["label"] = train_df["label"].str.lower()
train_df["target"] = train_df["label"].map({"normal": "Normal"}).fillna("Attack")
print(train_df["target"].value_counts())

train_df = train_df.drop(columns=["difficulty_level"])
test_df = test_df.drop(columns=["difficulty_level"])

project_root = Path(__file__).resolve().parent.parent

output_dir = project_root / "data" / "postprocess"
output_dir.mkdir(parents=True, exist_ok=True)

train_df.to_csv(output_dir / "prepared_train.csv", index=False)
test_df.to_csv(output_dir / "prepared_test.csv", index=False)

print(train_df.shape)
print(test_df.shape)