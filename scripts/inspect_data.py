import argparse
import pandas as pd
from pathlib import Path

parser = argparse.ArgumentParser()

parser.add_argument("--train", default="/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/data/processed/train.csv")
parser.add_argument("--test", default="/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/data/processed/test.csv")
parser.add_argument("--output", default="/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/data/postprocess/eda_summary.md")

args = parser.parse_args()

print(f"{args.train}")
print(f"{args.test}")
print(f"{args.output}")

test_df = pd.read_csv(args.test)
train_df = pd.read_csv(args.train)

output_path = Path(args.output)
output_path.parent.mkdir(parents=True, exist_ok=True)

with output_path.open("w", encoding="utf-8") as report:
    print("# EDA Summary\n", file=report)

    print(f"Train shape: {train_df.shape}", file=report)
    print(f"Test shape: {test_df.shape}\n", file=report)

    print("## Missing Values - Test\n", file=report)
    print(test_df.isna().sum().to_string(), file=report)

    print("\n## Duplicate Rows", file=report)
    print(f"Test: {test_df.duplicated().sum()}", file=report)
    print(f"Train: {train_df.duplicated().sum()}", file=report)

    print("\n## Label Distribution - Test\n", file=report)
    print(test_df["label"].value_counts().to_string(), file=report)

    print("\n## Label Distribution - Train\n", file=report)
    print(train_df["label"].value_counts().to_string(), file=report)

    print("\n## Missing Values - Train\n", file=report)
    print(train_df.isna().sum().to_string(), file=report)

    print(
        "\n> Note: KDDTest+.txt does not contain difficulty_level. "
        "This column is empty in the test CSV and will not be used as a model feature.",
        file=report,
    )