from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .config import CATEGORICAL_FEATURES, NUMERIC_FEATURES
from .data import model_frame


@dataclass
class ModelResult:
    name: str
    pipeline: Pipeline
    metrics: dict[str, float]
    confusion_matrix: list[list[int]]


def build_preprocessor() -> ColumnTransformer:
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )


def build_models(*, rf_estimators: int = 260) -> dict[str, Pipeline]:
    logistic = Pipeline(
        steps=[
            ("preprocess", build_preprocessor()),
            (
                "model",
                LogisticRegression(
                    class_weight="balanced",
                    max_iter=1200,
                    random_state=42,
                ),
            ),
        ]
    )
    random_forest = Pipeline(
        steps=[
            ("preprocess", build_preprocessor()),
            (
                "model",
                RandomForestClassifier(
                    n_estimators=rf_estimators,
                    max_depth=20,
                    min_samples_leaf=3,
                    max_features="sqrt",
                    bootstrap=True,
                    class_weight="balanced_subsample",
                    random_state=42,
                    n_jobs=-1,
                ),
            ),
        ]
    )
    return {"logistic_regression": logistic, "random_forest": random_forest}


def _metrics(y_true: pd.Series, pred: np.ndarray, prob: np.ndarray) -> dict[str, float]:
    return {
        "accuracy": float(accuracy_score(y_true, pred)),
        "precision": float(precision_score(y_true, pred, zero_division=0)),
        "recall": float(recall_score(y_true, pred, zero_division=0)),
        "f1": float(f1_score(y_true, pred, zero_division=0)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, pred)),
        "roc_auc": float(roc_auc_score(y_true, prob)),
    }


def train_and_evaluate_models(
    data: pd.DataFrame,
    *,
    test_size: float = 0.20,
    random_state: int = 42,
    rf_estimators: int = 260,
) -> tuple[dict[str, ModelResult], dict[str, Any]]:
    X, y = model_frame(data)
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        stratify=y,
        random_state=random_state,
    )

    results: dict[str, ModelResult] = {}
    for name, pipeline in build_models(rf_estimators=rf_estimators).items():
        pipeline.fit(X_train, y_train)
        pred = pipeline.predict(X_test)
        prob = pipeline.predict_proba(X_test)[:, 1]
        results[name] = ModelResult(
            name=name,
            pipeline=pipeline,
            metrics=_metrics(y_test, pred, prob),
            confusion_matrix=confusion_matrix(y_test, pred).astype(int).tolist(),
        )

    split_info = {
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "positive_train": int(y_train.sum()),
        "positive_test": int(y_test.sum()),
    }
    return results, split_info


def grouped_random_forest_importance(pipeline: Pipeline) -> pd.DataFrame:
    preprocessor = pipeline.named_steps["preprocess"]
    forest = pipeline.named_steps["model"]
    names = list(preprocessor.get_feature_names_out())
    importances = np.asarray(forest.feature_importances_)
    if len(names) != len(importances):
        raise ValueError("Transformed feature names and importance values have different lengths")

    def original_feature(transformed_name: str) -> str:
        if transformed_name.startswith("num__"):
            return transformed_name.removeprefix("num__")
        raw = transformed_name.removeprefix("cat__")
        for feature in sorted(CATEGORICAL_FEATURES, key=len, reverse=True):
            if raw == feature or raw.startswith(feature + "_"):
                return feature
        return raw

    grouped = pd.DataFrame(
        {
            "feature": [original_feature(name) for name in names],
            "importance": importances,
        }
    )
    grouped = grouped.groupby("feature", as_index=False)["importance"].sum()
    grouped["importance_pct"] = grouped["importance"] * 100
    return grouped.sort_values("importance", ascending=False)
