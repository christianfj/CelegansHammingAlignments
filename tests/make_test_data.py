#!/usr/bin/env python3
"""Makes the test data: 150 random 20-mers (queries), 1657 words (1500 random plus planted copies of 100 queries with
0 to 5 mismatches) and the expected counts, calculated by brute force. The seed is fixed, so the files are always the same.
Usage:  python3 tests/make_test_data.py        (writes into tests/data/)"""
import os, random
random.seed(7)
B = "ACGT"
rnd = lambda n=20: "".join(random.choice(B) for _ in range(n))
def mut(s, k):
    s = list(s)
    for i in random.sample(range(len(s)), k):
        s[i] = random.choice([c for c in B if c != s[i]])
    return "".join(s)
queries = [rnd() for _ in range(150)]
words = [rnd() for _ in range(1500)]
for q in queries[:100]:
    for k in random.choice([[0], [1], [2], [3], [4], [5], [1, 3], [2, 2, 4], [0, 5]]):
        words.append(mut(q, k))
random.shuffle(words)
ham = lambda a, b: sum(x != y for x, y in zip(a, b))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "queries.txt"), "w").write("\n".join(queries) + "\n")
open(os.path.join(out, "dictionary.txt"), "w").write("\n".join(words) + "\n")
with open(os.path.join(out, "expected_Hist.txt"), "w") as f:      # query, then the number of words at distance 0, 1, 2, 3, 4
    for q in queries:
        f.write(q + " " + " ".join(str(sum(ham(q, w) == d for w in words)) for d in range(5)) + "\n")
print(len(queries), "queries,", len(words), "words written to", out)
