-- PostgreSQL + pgvector (simplified)
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS users (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, role TEXT DEFAULT 'student', created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE IF NOT EXISTS amg_cards (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), user_id UUID REFERENCES users(id), front TEXT, back TEXT, ease REAL DEFAULT 2.5, interval_days INT DEFAULT 0, reps INT DEFAULT 0, due_date DATE DEFAULT CURRENT_DATE);
