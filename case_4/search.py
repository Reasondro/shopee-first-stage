from fastembed import TextEmbedding
import psycopg
from cosine import cosine_similarity

# ? DUMMY DATA

FOODS: list[str] = [
    'Cheeseburger with fries', 'Fried rice with egg', 'Beef noodle soup', 'Grilled chicken satay',
    'Iced coffee with milk', 'Hot jasmine tea', 'Orange juice', 'Chocolate cake',
    'Vanilla ice cream', 'Vegetable salad', 'Spicy fried chicken', 'Tuna sushi roll',
]

# TODO USE DIFFERENT EMBEDDING MODEL (gemma embedding 1 with fastemebd)
def embed(texts: list[str]) -> list[list[float]]:
    # ? a smallest free model on a laptop
    model = TextEmbedding('BAAI/bge-small-en-v1.5')
    return [vector.tolist() for vector in model.embed(texts)]

def my_search(db: psycopg.Connection, query: list[float]) -> list[tuple[str, float]]:
    foods = db.execute("SELECT name, embedding::real[] FROM food").fetchall()
    scores = [(name, cosine_similarity(vector, query)) for name, vector in foods]
    return sorted(scores, key=lambda food: food[1], reverse=True)[:3]
