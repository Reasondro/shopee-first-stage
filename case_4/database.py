import psycopg

DATABASE = 'postgresql://postgres:shopee@127.0.0.1:5434/postgres'

def store(db: psycopg.Connection, names: list[str], vectors: list[list[float]]) -> None:
    db.execute('CREATE EXTENSION IF NOT EXISTS vector')
    db.execute('CREATE TABLE IF NOT EXISTS food (name text PRIMARY KEY, embedding vector(384))')
    for name, vector in zip(names, vectors):
        db.execute('INSERT INTO food VALUES (%s, %s) ON CONFLICT DO NOTHING', (name, str(vector)))
