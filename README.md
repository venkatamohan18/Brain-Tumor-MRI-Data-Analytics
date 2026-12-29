# Dataset Setup and Data Dictionary

The original MRI images are not included. Obtain the exact authorized dataset used by the academic team; record its source URL, publisher, license, version and download date. Do not publish private scans, patient identifiers or unlicensed data.

## Expected local directory structure

```text
dataset/
    glioma/
    meningioma/
    pituitary/
    no_tumor/
```

The scripts also accept nested split folders such as `dataset/Training/glioma/` and recognize `notumor` and `no tumor` as aliases for `no_tumor`. A recognized class folder is required. The profiler does not generate or change any dataset split.

## Generated data dictionary

| Field | Description |
| --- | --- |
| relative_path | File path relative to the local dataset root; private |
| class_label | Normalized folder label (unrecognized labels are flagged) |
| status | valid or unreadable |
| width_px / height_px | Image dimensions in pixels |
| mode | Original decoded image color mode |
| sha256 | Exact file hash; used for detecting byte-identical duplicates |
| mean_intensity | Mean 8-bit grayscale intensity (0–255), for descriptive profiling only |
| duplicate_file | True for a file in a repeated-hash group |
| cross_class_duplicate | True when an identical file occurs under different known labels |
| error | Error category when image decoding fails |

The EDA script examines common image extensions (JPG, JPEG, PNG, BMP, TIFF, WEBP). It is not a DICOM reader. Output class counts represent image files, not unique people or clinical prevalence.

For evaluation, supply a private CSV from a genuinely held-out test set:

```csv
actual_label,predicted_label
```

Use four normalized labels above. Additional columns are ignored. Do not invent predictions or treat the demo screenshots as a test set.

Keep raw images, image inventories and predictions local. Publish only reviewed, non-identifying aggregate results for which the dataset license permits sharing.
