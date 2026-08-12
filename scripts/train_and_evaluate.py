import argparse
import pandas as pd

from src.nsl_kdd.preprocessing import build_preprocessor

parser = argparse.ArgumentParser()

parser.add_argument("--train",default="/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/data/postprocess/prepared_train.csv")
parser.add_argument("--test", default="/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/data/postprocess/prepared_test.csv")
parser.add_argument("--metrics-output")
parser.add_argument("--figures-dir")

args = parser.parse_args()

print(f"{args.train}")
print(f"{args.test}")
print(f"{args.metrics_output}")
print(f"{args.figures_dir}")

test_df = pd.read_csv(args.test)
train_df = pd.read_csv(args.train)

X_train = train_df.drop(columns=["label", "target"])
y_train = train_df["target"]

X_test = test_df.drop(columns=["label", "target"])
y_test = test_df["target"]

print(X_train.shape)
print(y_train.shape)
print(X_test.shape)
print(y_test.shape)

preprocessor = build_preprocessor(X_train)

X_train_transformed = preprocessor.fit_transform(X_train)
X_test_transformed = preprocessor.transform(X_test)

print("Transformed train:", X_train_transformed.shape)
print("Transformed test:", X_test_transformed.shape)