import json
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import STRATEGIES

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent
INPUTS_PATH = ROOT / "data" / "inputs" / "paper_pairs.json"
OUTPUTS_PATH = ROOT / "outputs" / "model_predictions.json"


def run_all(model_name: str = "gemini-2.5-flash") -> list[dict]:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    pairs = json.loads(INPUTS_PATH.read_text(encoding="utf-8"))
    results = []

    for pair in pairs:
        pair_id = pair["pair_id"]
        for strategy_name, template in STRATEGIES.items():
            prompt = template.format(
                paper_a_text=pair["paper_a_text"],
                paper_b_text=pair["paper_b_text"],
            )
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.0,
                ),
            )
            try:
                parsed = json.loads(response.text)
            except json.JSONDecodeError:
                parsed = {"raw_text": response.text, "parse_error": True}

            results.append({
                "pair_id": pair_id,
                "strategy": strategy_name,
                "model": model_name,
                "prediction": parsed,
            })

    OUTPUTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUTS_PATH.write_text(json.dumps(results, indent=2), encoding="utf-8")
    return results


if __name__ == "__main__":
    preds = run_all()
    print(f"Saved {len(preds)} predictions to {OUTPUTS_PATH}")
