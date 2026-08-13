import argparse
import pandas as pd
from pathlib import Path

parser = argparse.ArgumentParser()

PROJECT_ROOT = Path(__file__).resolve().parent.parent

parser.add_argument(
    "--train",
    default=PROJECT_ROOT / "data" / "processed" / "train.csv",
    type=Path,
)
parser.add_argument(
    "--test",
    default=PROJECT_ROOT / "data" / "processed" / "test.csv",
    type=Path,
)
parser.add_argument(
    "--output",
    default=PROJECT_ROOT / "data" / "postprocess" / "eda_summary.md",
    type=Path,
)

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
