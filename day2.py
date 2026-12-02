pattern = list("roygbv")
print(pattern)
c2i = {c: i for i, c in enumerate(pattern)}
p = open("./day2_input", "r").read()[:-1]
last_c  = "r"
d = 0
for c in p:
    delta = c2i[c] - c2i[last_c]
    delta = delta + 6 if delta <= 0 else delta
    d += delta
    last_c = c
print(d)

# Climb ladder
# Greedily, you could always use the pairs that has furthest distance
# y -> o
# o -> r
# ...
# There is no greater one.
# If we consider spanning tree algorithm or djisktra one, we continously add the smallest edge. 
# here we can do reverse.
# Let's start building this matrix.
from collections import Counter
counter = Counter(p)
print(counter)

# But then one problem arise. How do we chain these pairs together?
# Greedily is the simplest.
last_c = "r"
max_d = 0
rearranged = ""
for i in range(len(p)):
    j = c2i[last_c]
    while pattern[j] not in counter or (pattern[j] in counter and counter[pattern[j]] == 0):
        j = j - 1 if j > 0 else j + 5
    c = pattern[j]
    rearranged += c
    delta = c2i[c] - c2i[last_c]
    delta = delta + 6 if delta <= 0 else delta
    max_d += delta
    counter[c] -= 1
    last_c = c
print(rearranged, max_d)
