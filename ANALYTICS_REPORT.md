# Healthcare MRI Analytics: Analysis Plan and Interpretation

**Prepared for:** Palagani Venkata Mohan Kumar's Data Analyst portfolio  
**Status:** Analysis plan and executable utilities supplied; real dataset and predictions pending.

## Business / Research Question

How well does the labeled MRI dataset support a four-class image classification experiment, and which data quality issues and model errors should be investigated before drawing conclusions?

## Data quality checks

| Check | Measure | Decision |
| --- | --- | --- |
| Completeness | Readable image files / candidate image files | Investigate unreadable files |
| Class balance | Counts and percentages among readable, known-class files | Consider stratification, appropriate metrics and imbalance mitigation |
| Image consistency | Width, height and image modes | Standardize input dimensions according to the original model |
| Exact duplicates | SHA-256 groups with more than one file | Investigate duplicate and cross-class label conflicts before splitting |
| Intensity | Mean grayscale pixel intensity | Explore unusual values; not a medical measure |

## Evaluation plan

Use predictions from an untouched, independent test set. If possible, split by patient rather than image and check for duplicate or near-duplicate leakage. Freeze the model, label mapping, preprocessing and evaluation protocol before testing.

| Metric | Definition / purpose |
| --- | --- |
| Accuracy | Fraction of correct predictions |
| Precision | Of images predicted in a class, fraction actually in that class |
| Recall | Of labeled images in a class, fraction predicted correctly |
| F1-score | Harmonic mean of precision and recall |
| Macro F1 | Equally weighted average F1 across the four classes |
| Weighted F1 | Class F1 weighted by test-set support |
| Confusion matrix | Counts comparing true and predicted classes |

Review support next to each class metric. Zero-support classes make the evaluation incomplete; undefined metrics are set to zero by the script and must not be interpreted as measured performance.

## Findings from the academic documentation

- The project focuses on four-category MRI image classification and documents a web interface for image uploads and predictions.
- The report describes an EfficientNet-B0 application; its printed training code is a separate custom CNN with different model file names and class order.
- The reported 95–98% accuracy range is not independently supported by provided prediction files or exact test cohort information.
- A fresh dataset profile and independent prediction evaluation are needed to establish defensible quantitative results.

## Results to complete after running the analysis

| Item | Actual value |
| --- | --- |
| Authorized dataset source/version | Pending |
| Candidate image files | Pending |
| Readable files by class | Pending |
| Exact duplicates and cross-class conflicts | Pending |
| Independent evaluation image count | Pending |
| Accuracy / macro F1 / weighted F1 | Pending |
| Lowest-recall class and support | Pending |

## Optional Excel / Power BI Dashboard

Import the reviewed aggregate CSVs. Display total readable images, unreadable images, exact duplicate files, class distribution, confusion matrix, and accuracy/macro F1 when evaluation is available. Label all counts as images rather than patients. Do not add financial KPIs or clinical outcomes that are not present in the data.

## Scope

This is a portfolio analytics workflow for an academic image classification project, not a clinical diagnostic model. Dataset availability, licensing, original model files, representative sampling and clinical validation are unresolved.
