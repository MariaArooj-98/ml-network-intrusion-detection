# AI-Based Cyberattack and Network Intrusion Detection

## Current status

**In Development (starter).** A threshold evaluator for labeled defensive scores with confusion counts, recall, and false-positive rate.

## Project overview

Evaluate defensive anomaly and multiclass classifiers on labeled, offline network-flow datasets.

## Problem statement

Rare events can disappear behind aggregate metrics, while excessive false positives overwhelm defensive analysts.

## Research objectives

Compare detection models on offline benchmark flows, characterize error rates by class, and quantify the alert-review trade-off.

## Proposed methodology

1. Import published, pre-extracted benchmark flow records into an offline experiment.
2. Validate schemas and split by capture window before preprocessing or resampling.
3. Compare supervised classifiers with an unsupervised anomaly baseline.
4. Summarize per-class errors, false positives, score thresholds, and model explanations.

## Technology stack

The current starter uses Python 3.10+ and the standard library. Proposed stack: Python, scikit-learn, XGBoost, TensorFlow, Pandas, SHAP, Streamlit.

## Dataset sources

Use published labeled flow tables with documented capture splits and terms. Record dataset version, label definitions, and class counts.

- [CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html)
- [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset)
- [NSL-KDD](https://www.unb.ca/cic/datasets/nsl.html)

## Installation and checks

With Python 3.10 or later, clone the repository and run from its root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The starter needs no external packages or downloaded data.

## Planned features

- Offline flow analysis
- anomaly detection
- multiclass classification
- defensive feature preprocessing
- imbalance handling
- false-positive dashboard

## Development roadmap

1. Document dataset access and create a reproducible split.
2. Implement and evaluate the baseline pipeline.
3. Compare proposed methods and record limitations.
4. Publish reproducible findings and a demo after validation.

## Evaluation metrics

Report macro-F1, per-class precision and recall, PR-AUC, and false-positive rate on held-out capture windows. Track alert trade-offs across thresholds.

## Limitations

The starter evaluates sample scores offline. Model training, dataset import, and the analytics dashboard remain planned.

## Future improvements

A reproducible defensive benchmark and an error-analysis view for reviewing model behavior. Helps defenders interpret classifier limits and prioritize alert review on offline benchmark data.
