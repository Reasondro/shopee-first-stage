from cosine import dot,length, cosine_similarity

print("length", length([3,4]))
print("dot:", dot([3,4],[3,4]))
print("ten times longer", dot([3,4], [30,40]))

print("same direction:", cosine_similarity([3, 4], [3, 4]))
print("ten times longer:", cosine_similarity([3, 4], [30, 40]))
print("right angle:", cosine_similarity([1, 0], [0, 1]))
print("opposite:", cosine_similarity([3, 4], [-3, -4]))
