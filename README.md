# Brain Tumor Detection Using MRI Scans | Healthcare Data Analytics

## Project Overview

This final-year academic team project explores MRI image preprocessing and deep-learning-based classification of brain scans into four categories: glioma, meningioma, pituitary tumor, and no tumor. This portfolio edition emphasizes the data analytics lifecycle: dataset profiling, data quality assessment, class-distribution analysis, predictive modeling and evaluation.

**Portfolio owner:** Palagani Venkata Mohan Kumar | Data Analyst

## Objectives

- Understand the distribution of labeled MRI images.
- Identify unreadable images, unexpected image dimensions, and exact duplicates.
- Prepare image-level metadata for analysis in Python, Excel or Power BI.
- Document preprocessing and multi-class image classification.
- Evaluate model predictions with accuracy, precision, recall, F1-score and a confusion matrix once genuine held-out predictions are available.

## Original Application Preview

![Original Flask application upload interface](assets/application-preview.png)

*Source: team project report, Chapter 10, Screenshot 10.1 (PDF page 54). This is a historical application screenshot, not a live application or evidence of clinical validation.*

## Dataset

The academic report describes publicly available MRI image datasets collected through sources including Kaggle and Figshare. The exact dataset URL, license, version, image count and patient identifiers were not supplied for this portfolio edition. Obtain and document the original authorized dataset before executing the analysis. No MRI dataset or patient information is distributed here.

| Category | Description |
| --- | --- |
| glioma | MRI image labeled glioma |
| meningioma | MRI image labeled meningioma |
| pituitary | MRI image labeled pituitary tumor |
| no_tumor | MRI image labeled no tumor |

[Dataset setup and data dictionary](data/README.md)

## Analytics Workflow

```mermaid
flowchart LR
    A[Labeled MRI dataset] --> B[Inventory and quality checks]
    B --> C[Class distribution and EDA]
    C --> D[Image preprocessing]
    D --> E[CNN classification]
    E --> F[Held-out predictions]
    F --> G[Performance evaluation]
```

## Technical Stack

| Area | Tools and methods |
| --- | --- |
| Data profiling & visualization (portfolio scripts) | Python, Pandas, NumPy, Pillow, Matplotlib |
| Predictive model (academic report) | TensorFlow/Keras, CNN, EfficientNet-B0, OpenCV |
| Model evaluation | Scikit-learn, accuracy, precision, recall, F1-score, confusion matrix |
| Original application | Flask, HTML, CSS |
| Optional BI extension | Excel or Power BI using the exported aggregate CSV files |

## Original Implementation and Reproducibility

The report documents a Flask interface loading an EfficientNet-B0 model and using 224 × 224 RGB images. Its separate training-code listing defines a custom four-class Sequential CNN using OpenCV, normalization by 255, an 80/20 train-test split, Adam, categorical cross-entropy, 20 epochs and batch size 32. The two examples use different model filenames, preprocessing and label ordering. They must be reconciled against the original source and model before being treated as a single reproducible pipeline. The listed training code uses the test split during validation, so independent evaluation is needed.

The portfolio includes new, standalone analytics utilities; it does not include the original training files, Flask source, trained weights or verified evaluation outputs. They should be added from the original project only after checking compatibility and permissions.

## Getting Started: Analytics

1. Install Python 3.10+ and create a virtual environment.
2. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Place your authorized, de-identified MRI images into the class folders described in [data/README.md](data/README.md).
4. Run dataset profiling:

   ```bash
   python analysis/mri_data_profile.py --data-dir dataset --output-dir outputs/eda
   ```

5. Review the generated class distribution, quality summary, and charts. The private image inventory includes relative filenames and should not be published.
6. After obtaining predictions from an independent, labeled test set, create a CSV containing `actual_label,predicted_label` and run:

   ```bash
   python analysis/evaluate_predictions.py --predictions predictions.csv --output-dir outputs/evaluation
   ```

## Analytics Deliverables

| Output | Purpose |
| --- | --- |
| class_distribution.csv | Readable image counts and class shares |
| quality_summary.csv | File quality, duplicate and image-size checks |
| dataset_profile.png | Class counts and data quality visual summary |
| image_inventory.csv | Private image-level metadata used for auditing |
| evaluation_summary.csv | Accuracy and macro/weighted metrics |
| class_metrics.csv | Per-class precision, recall, F1-score and support |
| confusion_matrix.csv / confusion_matrix.png | Prediction errors by actual and predicted class |

These outputs are generated from your actual authorized data when you run the scripts. No sample or invented performance numbers are included. [Read the analysis plan and interpretation guide](docs/ANALYTICS_REPORT.md).

## Results and Limitations

The academic report's conclusion states an accuracy range of 95–98%, but does not supply sufficient reproducible evaluation outputs or test-set details to verify that figure. This repository therefore does not claim a validated accuracy. Exact duplicates are only one kind of leakage; use patient-level splitting where identifiers are legitimately available and verify performance on an untouched test cohort.

This work is an educational portfolio project, not a clinically validated diagnostic system. Prediction scores do not establish a diagnosis, and the model is not intended for individual medical decisions.

## Future Enhancements

- Reconcile training and application code and document the final label mapping.
- Add licensed dataset provenance and patient-level dataset splitting if supported.
- Generate actual evaluation metrics and class-wise performance charts.
- Build an Excel or Power BI dashboard using aggregate analytical outputs.

## Credits

Final-year academic team project, April 2026, Department of Electronics and Communication Engineering, Sri Venkateswara College of Engineering & Technology, Chittoor.

- M. Eswar
- M. Nithin
- N. Charan Kumar
- P. Praveen Kumar
- P. Venkata Mohan Kumar

Project guide: Mr. K. Muruganandam, Associate Professor.

Portfolio maintained by **Palagani Venkata Mohan Kumar** — Data Analyst | SQL | Power BI | Python | Excel.

**Academic and educational use only.** Verify permissions before redistributing team source code, model weights, datasets, or the full academic report.
