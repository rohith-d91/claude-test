-- Example table definition (Snowflake)
CREATE TABLE IF NOT EXISTS demo.public.example (
    id          NUMBER AUTOINCREMENT PRIMARY KEY,
    name        VARCHAR(255)    NOT NULL,
    created_at  TIMESTAMP_NTZ   DEFAULT CURRENT_TIMESTAMP()
);
