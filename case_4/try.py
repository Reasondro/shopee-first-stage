from cosine import dot,length, cosine_similarity

import psycopg
from database import DATABASE, store
from search import FOODS, embed, my_search

print("length", length([3,4]))
print("dot:", dot([3,4],[3,4]))
print("ten times longer", dot([3,4], [30,40]))

print("same direction:", cosine_similarity([3, 4], [3, 4]))
print("ten times longer:", cosine_similarity([3, 4], [30, 40]))
print("right angle:", cosine_similarity([1, 0], [0, 1]))
print("opposite:", cosine_similarity([3, 4], [-3, -4]))


hamburger_vector: list[float] = embed(["hamburger"])[0]
pizza_vector: list[float] = embed(["pizza"])[0]
print(len(hamburger_vector))
print([round(number, 3) for number in hamburger_vector[:4]])

with psycopg.connect(DATABASE) as db:
    store(db, FOODS, embed(FOODS))
    print(db.execute("SELECT count(*) FROM food").fetchone())

with psycopg.connect(DATABASE) as db:
    for name, score in my_search(db, embed(["hamburger"])[0]):
        print(round(score, 4), name)
