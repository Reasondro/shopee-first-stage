from fastembed import TextEmbedding
import psycopg
from psycopg.rows import TupleRow
from cosine import cosine_similarity

import sys
from database import DATABASE, store

# ? DUMMY DATA

FOODS: list[str] = [
    'Cheeseburger with fries', 'Fried rice with egg', 'Beef noodle soup', 'Grilled chicken satay',
    'Iced coffee with milk', 'Hot jasmine tea', 'Orange juice', 'Chocolate cake',
    'Vanilla ice cream', 'Vegetable salad', 'Spicy fried chicken', 'Tuna sushi roll',
]

# TODO USE DIFFERENT EMBEDDING MODEL (gemma embedding 1 with fastemebd)
def embed(texts: list[str]) -> list[list[float]]:
    # ? a smallest free model on a laptop
    model: TextEmbedding = TextEmbedding('BAAI/bge-small-en-v1.5')
    return [vector.tolist() for vector in model.embed(texts)]

def my_search(db: psycopg.Connection, query: list[float]) -> list[tuple[str, float]]:
    foods: list[TupleRow] = db.execute("SELECT name, embedding::real[] FROM food").fetchall()
    scores: list[tuple[str,float]] = [(name, cosine_similarity(vector, query)) for name, vector in foods]
    return sorted(scores, key=lambda food: food[1], reverse=True)[:3]

# ! PROOF the 'manual' search work just as fine as the databse built in one
def database_search(db: psycopg.Connection, query: list[float]) -> list[tuple[str, float]]:
    # ? <=> is cosine distance --> 1 minus that is the similarity
    return db.execute(
        "SELECT name, 1 - (embedding <=> %s::vector) FROM food ORDER BY 2 DESC LIMIT 3", (str(query),)
    ).fetchall()


if __name__ == "__main__":
    with psycopg.connect(DATABASE) as db:
        store(db, FOODS, embed(FOODS))
        query: list[float] = embed([sys.argv[1]])[0]
        print("mine:    ", [(name, round(score, 4)) for name, score in my_search(db, query)])
        print("database:", [(name, round(score, 4)) for name, score in database_search(db, query)])

# ? EXAMPLE proof
# *_* ☛ uv run case_4/search.py "something cold to drink"
# * mine:     [('Iced coffee with milk', 0.7502), ('Vanilla ice cream', 0.6921), ('Orange juice', 0.6542)]
# * database: [('Iced coffee with milk', 0.7502), ('Vanilla ice cream', 0.6921), ('Orange juice', 0.6542)]
