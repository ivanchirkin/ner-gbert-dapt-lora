# Reproducibility

This document describes how to reproduce the main artifacts of the project:
1) domain-adaptive pretraining (DAPT) base model
2) LoRA adapter for NER (token classification)
3) evaluation reports

Large artifacts (weights and full dataset) are hosted on Hugging Face.

## Hugging Face artifacts
- Base DAPT model:
  https://huggingface.co/IvanChirkin1994/gbert-large-dapt-milpol-de/tree/main
- LoRA adapter (NER):
  https://huggingface.co/IvanChirkin1994/gbert-large-lora-ner-milpol-de/tree/main
- Dataset:
  https://huggingface.co/datasets/IvanChirkin1994/milpol-ner-de/tree/main

## Repository pointers
- Training notebooks:
  - DAPT (MLM): `notebooks/01_dapt_mlm.ipynb`
  - LoRA for NER: `notebooks/02_lora_ner.ipynb`
- Annotation rules: `docs/annotation_guidelines.md`
- Reports:
  - DAPT eval: `reports_dapt/mlm_eval_metrics.json`
  - NER eval: `reports_ner/report.json`
  - HTML report: `reports_html_report/index.html`

## Environment

### Recommended
Use **Google Colab (GPU)** for training. It avoids local setup and large downloads.

### Local (optional)
If you want to run locally, create a Python environment (3.10+ recommended):

```bash
python -m venv .venv
Activate:

Windows PowerShell:

.\.venv\Scripts\Activate.ps1
Install dependencies:

pip install -r requirements.txt
Core libraries used:

torch

transformers

datasets

accelerate

peft

safetensors

Workflow overview
(Optional) Prepare/verify dataset format and label mapping.

Run DAPT notebook to obtain the domain-adapted base model.

Run LoRA NER notebook to obtain the NER adapter.

Upload artifacts to Hugging Face (or reuse the public ones linked above).

Verify metrics using provided reports.

Step 0: Dataset (optional)
The full dataset is available on Hugging Face:

IvanChirkin1994/milpol-ner-de

A small sample is provided in this GitHub repo:

data_sample/train_sample.jsonl

data_sample/val_sample.jsonl

data_sample/test_sample.jsonl

Label mapping used by the model:

reports_ner/label2id.json

Step 1: DAPT (domain-adaptive pretraining)
Open the notebook:

notebooks/01_dapt_mlm.ipynb

Recommended execution (Colab):

Open Google Colab.

File -> Open notebook -> GitHub.

Paste this repository URL and select notebooks/01_dapt_mlm.ipynb.

Run all cells top-to-bottom.

Inputs:

Domain text corpus (or prepared splits, depending on the notebook configuration).

Outputs:

Base model checkpoint (expected HF repo id):

IvanChirkin1994/gbert-large-dapt-milpol-de

Evaluation:

See reports_dapt/mlm_eval_metrics.json.

Step 2: LoRA fine-tuning for NER
Open the notebook:

notebooks/02_lora_ner.ipynb

Recommended execution (Colab):

Open Google Colab.

File -> Open notebook -> GitHub.

Paste this repository URL and select notebooks/02_lora_ner.ipynb.

Update the HF ids in the configuration cells:

Base model: IvanChirkin1994/gbert-large-dapt-milpol-de

Dataset: IvanChirkin1994/milpol-ner-de

Run all cells top-to-bottom.

Outputs:

LoRA adapter checkpoint (expected HF repo id):

IvanChirkin1994/gbert-large-lora-ner-milpol-de

Evaluation:

See reports_ner/report.json and the HTML report reports_html_report/index.html.

Step 3: Inference (optional)
A minimal inference script is provided:

src/infer.py

Note: the first run downloads the base model from Hugging Face (~1.3 GB).

PowerShell example:

python src\infer.py `
  --base_model IvanChirkin1994/gbert-large-dapt-milpol-de `
  --adapter IvanChirkin1994/gbert-large-lora-ner-milpol-de `
  --text "Hier steht ein Beispieltext fuer die Erkennung von Entitaeten."
Common issues
Windows symlink warning (HF cache)
On Windows you may see a warning about symlinks in the Hugging Face cache.
It is not an error. If needed:

enable Windows Developer Mode, or

suppress the warning by setting environment variable:

HF_HUB_DISABLE_SYMLINKS_WARNING=1

Head/classifier mismatch
If inference fails due to a token-classification head mismatch, publish a merged full NER checkpoint on Hugging Face (base + classifier + adapter merged), or load the correct head defined by your training setup.

How to cite
If you use this repository, please use CITATION.cff.