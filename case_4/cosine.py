from math import sqrt

def dot(a: list[float], b: list[float]) -> float:
    return sum(x*y for x,y in zip(a,b))

def length(m: list[float]) -> float:
    return sqrt(dot(m,m))

def cosine_similarity(a:list[float], b:list[float]) -> float:
    return dot(a,b) / (length(a) * length(b))
