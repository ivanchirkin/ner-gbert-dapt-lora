import argparse
import json
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline


def build_pipeline(base_model: str, adapter: str | None):
    tokenizer = AutoTokenizer.from_pretrained(adapter or base_model, use_fast=True)

    model = AutoModelForTokenClassification.from_pretrained(base_model)

    if adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, adapter)

    return pipeline(
        task="token-classification",
        model=model,
        tokenizer=tokenizer,
        aggregation_strategy="simple",
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base_model", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--text", required=True)
    args = ap.parse_args()

    nlp = build_pipeline(args.base_model, args.adapter)
    ents = nlp(args.text)
    print(json.dumps(ents, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
