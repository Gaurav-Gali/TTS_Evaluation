-- Models metadata
CREATE TABLE IF NOT EXISTS models (
    model_id TEXT PRIMARY KEY,
    provider TEXT,
    model_name TEXT,
    role TEXT,
    inference_type TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Evaluation facts
CREATE TABLE IF NOT EXISTS evaluations (
    eval_id TEXT PRIMARY KEY,

    model_id TEXT,
    category TEXT,
    category_group TEXT,
    voice TEXT,
    prompt_id TEXT,

    similarity REAL,
    mcd REAL,
    mfcc_l2 REAL,
    pitch_mae REAL,
    duration_diff REAL,
    rms_diff REAL,

    normalized_score REAL,
    grade TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (model_id) REFERENCES models(model_id)
);

-- Helpful indexes
CREATE INDEX IF NOT EXISTS idx_eval_model ON evaluations(model_id);
CREATE INDEX IF NOT EXISTS idx_eval_category ON evaluations(category);
CREATE INDEX IF NOT EXISTS idx_eval_group ON evaluations(category_group);
