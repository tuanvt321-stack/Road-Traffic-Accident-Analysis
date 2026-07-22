from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from .data import load_collision_data, prepare_collision_data
from .modeling import train_and_evaluate_models
from .persistence import load_model, save_model


def _train(args: argparse.Namespace) -> None:
    raw = load_collision_data(args.csv, nrows=args.nrows)
    data = prepare_collision_data(raw)
    results, split_info = train_and_evaluate_models(data, rf_estimators=args.rf_estimators)

    selected = results[args.model]
    save_model(selected.pipeline, args.model_output)
    metrics = {
        "selected_model": args.model,
        "split": split_info,
        "models": {
            name: {
                "metrics": result.metrics,
                "confusion_matrix": result.confusion_matrix,
            }
            for name, result in results.items()
        },
    }
    output = Path(args.metrics_output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


def _predict(args: argparse.Namespace) -> None:
    model = load_model(args.model)
    raw = load_collision_data(args.csv)
    prepared = prepare_collision_data(raw)
    feature_columns = model.named_steps["preprocess"].feature_names_in_
    probability = model.predict_proba(prepared[list(feature_columns)])[:, 1]
    prediction = (probability >= args.threshold).astype(int)
    output = raw.loc[prepared.index].copy()
    output["predicted_severe"] = prediction
    output["predicted_severe_probability"] = probability
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(path, index=False)
    print(f"Saved {len(output)} predictions to {path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Road traffic accident severity analysis")
    subparsers = parser.add_subparsers(dest="command", required=True)

    train = subparsers.add_parser("train", help="Train and evaluate models")
    train.add_argument("csv")
    train.add_argument("--model", choices=["logistic_regression", "random_forest"], default="random_forest")
    train.add_argument("--model-output", default="artifacts/road_severity_model.joblib")
    train.add_argument("--metrics-output", default="outputs/model_metrics.json")
    train.add_argument("--nrows", type=int, default=None)
    train.add_argument("--rf-estimators", type=int, default=260)
    train.set_defaults(func=_train)

    predict = subparsers.add_parser("predict", help="Predict severity for rows in a CSV")
    predict.add_argument("csv")
    predict.add_argument("--model", default="artifacts/road_severity_model.joblib")
    predict.add_argument("--output", default="outputs/predictions.csv")
    predict.add_argument("--threshold", type=float, default=0.5)
    predict.set_defaults(func=_predict)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
