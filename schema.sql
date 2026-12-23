-- Schema for the URL shortener. Run once: psql -d dbname -f schema.sql
CREATE TABLE IF NOT EXISTS urlcode(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    url TEXT NOT NULL UNIQUE,
    code TEXT NOT NULL UNIQUE, 
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);