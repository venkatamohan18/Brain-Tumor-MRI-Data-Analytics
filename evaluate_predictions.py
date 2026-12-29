"""Evaluate genuine predictions from an independently labeled test set."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, ConfusionMatrixDisplay)

CLASSES = ["glioma", "meningioma", "pituitary", "no_tumor"]
ALIASES = {"notumor": "no_tumor", "no tumor": "no_tumor"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    df = pd.read_csv(args.predictions)
    required = ["actual_label", "predicted_label"]
    if not set(required).issubset(df.columns) or df.empty:
        parser.error("Provide a nonempty CSV containing actual_label and predicted_label.")
    for col in required:
        df[col] = df[col].astype("string").str.strip().str.lower().replace(ALIASES)
        if df[col].isna().any() or not df[col].isin(CLASSES).all():
            parser.error(f"Unexpected or missing label in {col}; use the four documented classes.")

    actual, predicted = df.actual_label, df.predicted_label
    report = classification_report(actual, predicted, labels=CLASSES,
                                   output_dict=True, zero_division=0)
    missing = [c for c in CLASSES if c not in set(actual)]
    summary = pd.DataFrame([
        ("evaluation_images", len(df)),
        ("accuracy", accuracy_score(actual, predicted)),
        ("macro_f1_four_classes", report["macro avg"]["f1-score"]),
        ("weighted_f1", report["weighted avg"]["f1-score"]),
        ("classes_without_test_examples", len(missing)),
    ], columns=["metric", "value"])
    class_metrics = pd.DataFrame.from_dict({c: report[c] for c in CLASSES},
                                           orient="index")
    class_metrics.index.name = "class_label"
    matrix = confusion_matrix(actual, predicted, labels=CLASSES)
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out / "evaluation_summary.csv", index=False)
    class_metrics.to_csv(out / "class_metrics.csv")
    pd.DataFrame(matrix, index=CLASSES, columns=CLASSES).rename_axis(
        "actual_label").to_csv(out / "confusion_matrix.csv")
    fig, ax = plt.subplots(figsize=(7, 5.6), constrained_layout=True)
    ConfusionMatrixDisplay(matrix, display_labels=CLASSES).plot(ax=ax,
        cmap="Blues", colorbar=False, values_format="d", xticks_rotation=25)
    ax.set_title("Confusion matrix: supplied test predictions")
    fig.savefig(out / "confusion_matrix.png", dpi=180)
    plt.close(fig)
    print(summary.to_string(index=False))
    if missing:
        print("Warning: no test examples for", ", ".join(missing))
    print("Metrics describe the supplied predictions only; independent clinical validation is not implied.")


if __name__ == "__main__":
    main()
