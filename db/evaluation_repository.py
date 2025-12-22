from typing import Optional, Dict, Any, List
from .database import Database

class EvaluationRepository:
    def __init__(self, db: Database):
        self.db = db

    # ---------- CREATE ----------
    def add(self, data: Dict[str, Any]):
        self.db.execute(
            """
            INSERT INTO evaluations (
                eval_id,
                model_id,
                category,
                category_group,
                voice,
                prompt_id,
                similarity,
                mcd,
                mfcc_l2,
                pitch_mae,
                duration_diff,
                rms_diff,
                normalized_score,
                grade
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["eval_id"],
                data["model_id"],
                data["category"],
                data["category_group"],
                data["voice"],
                data["prompt_id"],
                data["similarity"],
                data["mcd"],
                data["mfcc_l2"],
                data["pitch_mae"],
                data["duration_diff"],
                data["rms_diff"],
                data["normalized_score"],
                data["grade"],
            ),
        )

    # ---------- READ (flexible filters) ----------
    def get(
        self,
        *,
        eval_id: Optional[str] = None,
        model_id: Optional[str] = None,
        category: Optional[str] = None,
        category_group: Optional[str] = None,
        voice: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        query = "SELECT * FROM evaluations WHERE 1=1"
        params = []

        if eval_id:
            query += " AND eval_id=?"
            params.append(eval_id)
        if model_id:
            query += " AND model_id=?"
            params.append(model_id)
        if category:
            query += " AND category=?"
            params.append(category)
        if category_group:
            query += " AND category_group=?"
            params.append(category_group)
        if voice:
            query += " AND voice=?"
            params.append(voice)

        return self.db.fetch_all(query, tuple(params))

    # ---------- UPDATE ----------
    def update(self, eval_id: str, updates: Dict[str, Any]):
        if not updates:
            return

        fields = ", ".join(f"{k}=?" for k in updates.keys())
        values = list(updates.values())
        values.append(eval_id)

        self.db.execute(
            f"UPDATE evaluations SET {fields} WHERE eval_id=?",
            tuple(values),
        )

    # ---------- DELETE ----------
    def delete(self, eval_id: str):
        self.db.execute(
            "DELETE FROM evaluations WHERE eval_id=?",
            (eval_id,),
        )

    # ---------- CONVENIENCE ----------
    def list_by_model(self, model_id: str) -> List[Dict[str, Any]]:
        return self.get(model_id=model_id)

    def list_core(self, model_id: Optional[str] = None):
        return self.get(model_id=model_id, category_group="core")

    def list_task_specific(self, model_id: Optional[str] = None):
        return self.get(model_id=model_id, category_group="task_specific")
