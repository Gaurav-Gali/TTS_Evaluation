from .database import Database

def init_db():
    db = Database("evaluation.sqlite")

    with open("db/schema.sql", "r") as f:
        schema = f.read()

    db.execute(schema)
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_db()
