"""Profile authorized, de-identified image files without altering the dataset."""
import argparse
import hashlib
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image, ImageOps

CLASSES = ["glioma", "meningioma", "pituitary", "no_tumor"]
ALIASES = {"glioma": "glioma", "meningioma": "meningioma",
           "pituitary": "pituitary", "notumor": "no_tumor",
           "no_tumor": "no_tumor", "no tumor": "no_tumor"}
EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}


def label_from_path(relative):
    for part in reversed(relative.parts[:-1]):
        if part.lower() in ALIASES:
            return ALIASES[part.lower()]
    return "unknown"


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    root = args.data_dir.resolve()
    out = args.output_dir.resolve()
    if not root.is_dir():
        parser.error("Data directory does not exist.")
    if out == root or root in out.parents:
        parser.error("Keep outputs outside the dataset directory.")
    files = sorted(p for p in root.rglob("*")
                   if p.is_file() and p.suffix.lower() in EXTENSIONS)
    if not files:
        parser.error("No supported image files found; see data/README.md.")

    rows = []
    for path in files:
        rel = path.relative_to(root)
        row = dict(relative_path=rel.as_posix(), class_label=label_from_path(rel),
                   status="unreadable", width_px=None, height_px=None, mode=None,
                   sha256=None, mean_intensity=None, error=None)
        try:
            row["sha256"] = sha256_file(path)
            with Image.open(path) as img:
                img.load()
                row.update(width_px=img.width, height_px=img.height, mode=img.mode,
                           mean_intensity=float(np.asarray(ImageOps.grayscale(img)).mean()),
                           status="valid")
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            row["error"] = type(exc).__name__
        rows.append(row)

    df = pd.DataFrame(rows)
    df["duplicate_file"] = df.sha256.notna() & df.sha256.duplicated(keep=False)
    known_hashes = df[df.sha256.notna() & df.class_label.isin(CLASSES)]
    conflicts = known_hashes.groupby("sha256").class_label.nunique()
    df["cross_class_duplicate"] = df.sha256.isin(conflicts[conflicts > 1].index)
    valid = df[df.status.eq("valid")]
    labeled = valid[valid.class_label.isin(CLASSES)]
    counts = labeled.class_label.value_counts().reindex(CLASSES, fill_value=0)
    distribution = counts.rename("readable_image_count").rename_axis("class_label").reset_index()
    distribution["share_percent"] = (
        100 * distribution.readable_image_count / len(labeled) if len(labeled) else 0.0
    )
    summary = pd.DataFrame([
        ("candidate_image_files", len(df)),
        ("readable_files", len(valid)),
        ("unreadable_files", int(df.status.eq("unreadable").sum())),
        ("unknown_label_files", int(df.class_label.eq("unknown").sum())),
        ("readable_known_label_files", len(labeled)),
        ("exact_duplicate_files", int(df.duplicate_file.sum())),
        ("duplicate_hash_groups", int(df.loc[df.duplicate_file, "sha256"].nunique())),
        ("cross_class_duplicate_files", int(df.cross_class_duplicate.sum())),
        ("distinct_readable_dimensions", len(valid[["width_px", "height_px"]].drop_duplicates())),
    ], columns=["metric", "value"])

    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "image_inventory.csv", index=False)
    distribution.to_csv(out / "class_distribution.csv", index=False)
    summary.to_csv(out / "quality_summary.csv", index=False)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
    bars = axes[0].bar(distribution.class_label, distribution.readable_image_count, color="#267b91")
    axes[0].bar_label(bars, padding=3)
    axes[0].set_ylim(0, max(1, int(counts.max())) * 1.2)
    axes[0].set_title("Readable images by class")
    axes[0].set_ylabel("Image files")
    axes[0].tick_params(axis="x", rotation=20)
    quality_labels = ["Unreadable", "Unknown label", "Exact duplicate", "Cross-class duplicate"]
    values = [int(df.status.eq("unreadable").sum()), int(df.class_label.eq("unknown").sum()),
              int(df.duplicate_file.sum()), int(df.cross_class_duplicate.sum())]
    bars = axes[1].barh(quality_labels, values, color="#dd9962")
    axes[1].bar_label(bars, padding=3)
    axes[1].set_xlim(0, max(1, max(values)) * 1.22)
    axes[1].set_title("Quality flags (may overlap)")
    axes[1].set_xlabel("Image files")
    fig.suptitle("MRI dataset profile", fontsize=14, fontweight="bold")
    fig.savefig(out / "dataset_profile.png", dpi=180)
    plt.close(fig)
    print(summary.to_string(index=False))
    print("Saved local analysis outputs. Review and aggregate before publishing.")


if __name__ == "__main__":
    main()
