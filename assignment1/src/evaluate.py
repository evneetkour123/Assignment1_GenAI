import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD_DIR = ROOT / "data" / "gold"
PRED_PATH = ROOT / "outputs" / "model_predictions.json"


def main() -> None:
    golds = {}
    for p in sorted(GOLD_DIR.glob("pair_*_gold.json")):
        obj = json.loads(p.read_text(encoding="utf-8"))
        golds[obj["pair_id"]] = obj

    preds = json.loads(PRED_PATH.read_text(encoding="utf-8"))
    print(f"{'Pair ID':<12} | {'Strategy':<20} | {'Gold Type':<27} | {'Pred Type':<27} | Match")
    print("-" * 102)
    for row in preds:
        pid = row["pair_id"]
        gold_type = golds[pid]["conflict_type"]
        pred_type = row["prediction"].get("conflict_type", "ERROR")
        match = "YES" if gold_type == pred_type else "NO"
        print(f"{pid:<12} | {row['strategy']:<20} | {gold_type:<27} | {pred_type:<27} | {match}")


if __name__ == "__main__":
    main()
