from typing import Optional, Dict, Any
from .database import Database

class ModelRepository:
    def __init__(self, db: Database):
        self.db = db

    def get(
        self,
        *,
        model_id: Optional[str] = None,
        model_name: Optional[str] = None,
    ) -> Optional[Dict[str, Any]]:
        if model_id:
            return self.db.fetch_one(
                "SELECT * FROM models WHERE model_id=?",
                (model_id,),
            )

        if model_name:
            return self.db.fetch_one(
                "SELECT * FROM models WHERE model_name=?",
                (model_name,),
            )

        raise ValueError("Either model_id or model_name must be provided")

    def list(self):
        return self.db.fetch_all("SELECT * FROM models")

    def add(self, data: Dict[str, Any]):
        self.db.execute(
            """
            INSERT OR REPLACE INTO models
            (model_id, provider, model_name, role, inference_type)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                data["model_id"],
                data["provider"],
                data["model_name"],
                data["role"],
                data["inference_type"],
            ),
        )

    def delete(self, model_id: str):
        self.db.execute(
            "DELETE FROM models WHERE model_id=?",
            (model_id,),
        )
