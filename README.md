# ner-gbert-dapt-lora

Open-source NER project for German military-political texts using:
- **Domain-adaptive pretraining (DAPT)** to adapt a German BERT model to the domain
- **LoRA fine-tuning** for **named entity recognition (token classification)**
- A custom entity schema (incl. **UNIT** and **WEAPON**)

## Hugging Face artifacts (weights & data)
Weights and datasets are hosted on Hugging Face (not stored in this GitHub repo):

- **Base DAPT model**  
  https://huggingface.co/IvanChirkin1994/gbert-large-dapt-milpol-de/tree/main

- **LoRA adapter (NER)**  
  https://huggingface.co/IvanChirkin1994/gbert-large-lora-ner-milpol-de/tree/main

- **Dataset**  
  https://huggingface.co/datasets/IvanChirkin1994/milpol-ner-de/tree/main

## Repository structure
- `src/` — minimal inference code
- `docs/` — annotation guidelines + reproducibility notes
- `reports_ner/` — NER metrics report, label mapping, dataset statistics
- `reports_dapt/` — DAPT evaluation metrics
- `reports_html_report/` — HTML report with plots

## Requirements
This repo provides a minimal inference example.  
Note: **the first run downloads the base model from Hugging Face (~1.3 GB)**.

Install dependencies:

```bash
pip install -r requirements.txt

##Inference (optional example)
##PowerShell (Windows)
##python src\infer.py `
  --base_model IvanChirkin1994/gbert-large-dapt-milpol-de `
  --adapter IvanChirkin1994/gbert-large-lora-ner-milpol-de `
  --text "Hier steht ein Beispieltext fuer die Erkennung von Entitaeten."


## Results

- Test metrics (from `reports_ner/report.json`): **F1=0.745**, **Precision=0.600**, **Recall=0.981**.

- Dataset stats (from `reports_ner/dataset_stats.json`):
  - `train.n_samples`: 1600
  - `train.tokens_mean`: 26.360625
  - `train.tokens_median`: 25.0
  - `train.tokens_p95`: 44.0
  - `train.entities_mean_per_sample`: 1.08125
  - `train.entity_mentions_B.UNIT`: 353
  - `train.entity_mentions_B.WEAPON`: 331
  - `train.entity_mentions_B.LOC`: 365
  - `train.entity_mentions_B.PER`: 336
  - `train.entity_mentions_B.ORG`: 345

## Training
- DAPT (MLM): `notebooks/01_dapt_mlm.ipynb`
- LoRA for NER: `notebooks/02_lora_ner.ipynb`
