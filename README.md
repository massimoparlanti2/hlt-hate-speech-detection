# Hate Speech Detection: cross-dataset and cross-lingual transfer

Project for the **Human Language Technologies** course (University of Pisa, 2026), group 13, topic 5: *Hate Speech and Offensive Language Detection*.

We fine-tune pretrained encoders (HateBERT and XLM-RoBERTa) for binary hate speech detection and study how well they transfer **across datasets** (HateXplain ↔ TweetEval) and **across languages** (English → Italian, HaSpeeDe 2), with attention to class imbalance, threshold calibration and identity-term bias.

**Authors:** Massimo XX, Laura Corti

## Repository structure

```
notebooks/      the six notebooks, to be run in order (commentary in Italian)
src/            hlt_utils.py: shared functions (text normalization, deduplication, HateXplain labels)
results/        tables (CSV) and figures produced by the notebooks
  eda/          dataset statistics
  baselines/    majority and TF-IDF + logistic regression baselines
  finetune/     metrics, training histories and per-example predictions of every run
  analysis/     AUC, threshold analysis, bias analysis, figures for the report
report/         final report and poster (PDF)
```

## Notebooks

| # | Notebook | What it does |
|---|---|---|
| 01 | `01_eda.ipynb` | Exploratory analysis of the three datasets: class balance, lengths, placeholders, duplicates, annotator agreement, targets |
| 02 | `02_prepare_data.ipynb` | Cleans the training sets, builds a validation split for HaSpeeDe, saves the processed splits |
| 03 | `03_baselines.ipynb` | Majority and character TF-IDF + logistic regression baselines, in-domain and cross-dataset |
| 04 | `04_finetune.ipynb` | Fine-tuning of HateBERT and XLM-R (5 runs), in-domain, cross-dataset and zero-shot English → Italian |
| 04b | `04b_esperimenti.ipynb` | Additional experiments: 3 seeds, training on HateXplain + TweetEval, protocol B, quantity vs diversity, few-shot Italian |
| 05 | `05_analysis.ipynb` | Analysis of all predictions: AUC, decision threshold, TweetEval test shift, news headlines, identity-term bias |

## Datasets

All datasets are downloaded from the Hugging Face Hub inside the notebooks:

- HateXplain: [`Hate-speech-CNERG/hatexplain`](https://huggingface.co/datasets/Hate-speech-CNERG/hatexplain)
- TweetEval, hate task: [`cardiffnlp/tweet_eval`](https://huggingface.co/datasets/cardiffnlp/tweet_eval)
- HaSpeeDe 2 (EVALITA 2020): [`evalitahf/hatespeech_detection`](https://huggingface.co/datasets/evalitahf/hatespeech_detection)

HateXplain labels are binarized in two ways: **protocol A** (hatespeech = 1, offensive and normal = 0), used as the main setting, and **protocol B** (hatespeech and offensive = 1), used as a sensitivity analysis.

## How to run

The notebooks were run on **Google Colab** (notebooks 04 and 04b need a GPU; we used a T4).

1. Copy this repository to your Google Drive as `MyDrive/HLT_progetto` (the notebooks read and write files under `/content/drive/MyDrive/HLT_progetto`).
2. Open the notebooks in Colab in order (01 → 05) and run all cells. Notebook 01 also writes `src/hlt_utils.py`, which the following notebooks import.
3. Finished runs are detected and skipped, so a notebook can be re-run after a Colab disconnection without repeating finished work.

Main libraries: `transformers`, `datasets` (< 4 for notebooks 01 and 02, because HateXplain is loaded with a loading script), `scikit-learn`, `pandas`, `torch`, `matplotlib`.

Model checkpoints are not included in the repository (each is over 1 GB); all predictions needed to reproduce the analysis are in `results/finetune/`.
