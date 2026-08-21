import argparse
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from src.nsl_kdd.preprocessing import build_preprocessor
from src.nsl_kdd.models import build_model_pipelines

from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)

parser = argparse.ArgumentParser()

PROJECT_ROOT = Path(__file__).resolve().parent.parent

parser.add_argument(
    "--train",
    default=PROJECT_ROOT / "data" / "postprocess" / "prepared_train.csv",
    type=Path,
)
parser.add_argument(
    "--test",
    default=PROJECT_ROOT / "data" / "postprocess" / "prepared_test.csv",
    type=Path,
)
parser.add_argument(
    "--metrics-output",
    default=PROJECT_ROOT / "reports" / "metrics.csv",
    type=Path,
)
parser.add_argument(
    "--figures-dir",
    default=PROJECT_ROOT / "reports" / "figures",
    type=Path,
)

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
model_pipelines = build_model_pipelines(preprocessor)

for name, pipeline in model_pipelines.items():
    print(f"Training: {name}")

    pipeline.fit(X_train, y_train)

    print(f"Finished: {name}")

predictions = {}

for name, pipeline in model_pipelines.items():
    predictions[name] = pipeline.predict(X_test)

    print(f"{name} first predictions:")
    print(predictions[name][:5])

metrics_rows = []

for name, y_pred in predictions.items():
    acc = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, pos_label="Attack", zero_division=0)
    recall = recall_score(y_test, y_pred, pos_label="Attack", zero_division=0)
    f1 = f1_score(y_test, y_pred, pos_label="Attack", zero_division=0)

    metrics_rows.append({
        "model": name,
        "accuracy": acc,
        "precision_attack": precision,
        "recall_attack": recall,
        "f1_attack": f1,
    })
    
    confusion_display = ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        labels=["Normal", "Attack"],
        cmap="Blues",
        values_format="d"
    )

    confusion_display.ax_.set_title(f"{name} Confusion Matrix")
    plt.tight_layout()

    figures_dir = args.figures_dir
    figures_dir.mkdir(parents=True, exist_ok=True)

    plt.savefig(
        figures_dir / f"{name}_confusion_matrix.png",
        dpi=150,
        bbox_inches="tight",
    )

    plt.close()

    print(f"\n{name}")
    print(f"Accuracy: {acc:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-score: {f1:.4f}")

metrics_output = Path(args.metrics_output)
metrics_output.parent.mkdir(parents=True, exist_ok=True)

pd.DataFrame(metrics_rows).to_csv(metrics_output, index=False)

print(f"Metrics saved to: {metrics_output}")
