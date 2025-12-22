import json
import os
from typing import Dict, List

import numpy as np

from db.database import Database
from db.evaluation_repository import EvaluationRepository


class Normalize:
    DB_PATH = "../evaluation.sqlite"
    STATS_DIR = "../stats"
    STATS_FILE = "stats_v1.json"

    RAW_METRICS = [
        "mcd",
        "mfcc_l2",
        "pitch_mae",
        "duration_diff",
        "rms_diff",
    ]

    WEIGHTS = {
        "similarity": 0.35,
        "mcd": 0.20,
        "mfcc_l2": 0.15,
        "pitch_mae": 0.10,
        "duration_diff": 0.10,
        "rms_diff": 0.10,
    }

    @staticmethod
    def _clamp(x: float) -> float:
        return max(0.0, min(1.0, x))

    @staticmethod
    def _inv_norm(value: float, p10: float, p90: float) -> float:
        if p90 == p10:
            return 1.0
        return Normalize._clamp((p90 - value) / (p90 - p10))

    @staticmethod
    def gen_stats() -> Dict[str, Dict[str, float]]:
        db = Database(Normalize.DB_PATH)
        repo = EvaluationRepository(db)

        rows = repo.get()
        if not rows:
            raise ValueError("No evaluations found in DB to compute stats")

        metric_values = {k: [] for k in Normalize.RAW_METRICS}

        for r in rows:
            for k in Normalize.RAW_METRICS:
                if r[k] is not None:
                    metric_values[k].append(r[k])

        stats = {}
        for metric, values in metric_values.items():
            if len(values) < 10:
                raise ValueError(
                    f"Not enough samples to compute stats for {metric}"
                )

            stats[metric] = {
                "p10": float(np.percentile(values, 10)),
                "p90": float(np.percentile(values, 90)),
            }

        os.makedirs(Normalize.STATS_DIR, exist_ok=True)
        path = os.path.join(Normalize.STATS_DIR, Normalize.STATS_FILE)

        with open(path, "w") as f:
            json.dump(stats, f, indent=2)

        print(f"Stats generated and frozen at {path}")
        return stats

    @staticmethod
    def load_stats() -> Dict[str, Dict[str, float]]:
        path = os.path.join(Normalize.STATS_DIR, Normalize.STATS_FILE)
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Stats file not found: {path}. Run gen_stats() first."
            )

        with open(path) as f:
            return json.load(f)

    @staticmethod
    def normalize_metrics(
        raw: Dict[str, float],
        stats: Dict[str, Dict[str, float]],
    ) -> Dict[str, float]:

        normalized = {
            "similarity": Normalize._clamp(raw["similarity"]),
        }

        for metric in Normalize.RAW_METRICS:
            normalized[metric] = Normalize._inv_norm(
                raw[metric],
                stats[metric]["p10"],
                stats[metric]["p90"],
            )

        return normalized

    @staticmethod
    def aggregate(norm: Dict[str, float]) -> float:
        score = 0.0
        for k, w in Normalize.WEIGHTS.items():
            score += w * norm[k]
        return score

    @staticmethod
    def grade(score: float) -> str:
        if score >= 0.85:
            return "Good"
        if score >= 0.70:
            return "Acceptable"
        return "Bad"

    @staticmethod
    def backfill():
        stats = Normalize.load_stats()

        db = Database(Normalize.DB_PATH)
        repo = EvaluationRepository(db)

        rows = repo.get()
        if not rows:
            raise ValueError("No evaluations found to backfill")

        for r in rows:
            raw_metrics = {
                "similarity": r["similarity"],
                "mcd": r["mcd"],
                "mfcc_l2": r["mfcc_l2"],
                "pitch_mae": r["pitch_mae"],
                "duration_diff": r["duration_diff"],
                "rms_diff": r["rms_diff"],
            }

            norm = Normalize.normalize_metrics(raw_metrics, stats)
            score = Normalize.aggregate(norm)
            grade = Normalize.grade(score)

            repo.update(
                eval_id=r["eval_id"],
                updates={
                    "normalized_score": score,
                    "grade": grade,
                },
            )

        print("Backfilling complete: normalized_score and grade updated")
