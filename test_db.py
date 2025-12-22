from db.database import Database
from db.model_repository import ModelRepository

def test_models():
    db = Database("evaluation.sqlite")
    models = ModelRepository(db)

    kokoro_model = {
        "model_id": "kokoro_af_heart",
        "provider": "kokoro",
        "model_name": "Kokoro 82M (af_heart)",
        "role": "candidate",
        "inference_type": "local",
    }

    print("\n--- ADD MODEL ---")
    models.add(kokoro_model)
    print("Added:", kokoro_model["model_id"])

    print("\n--- FETCH BY model_id ---")
    m1 = models.get(model_id="kokoro_af_heart")
    print(m1)

    print("\n--- FETCH BY model_name ---")
    m2 = models.get(model_name="Kokoro 82M (af_heart)")
    print(m2)

    print("\n--- DELETE MODEL ---")
    models.delete("kokoro_af_heart")
    print("Deleted:", kokoro_model["model_id"])

    print("\n--- FETCH AFTER DELETE (should be None) ---")
    m3 = models.get(model_id="kokoro_af_heart")
    print(m3)

if __name__ == "__main__":
    test_models()
