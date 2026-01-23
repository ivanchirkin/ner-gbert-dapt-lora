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