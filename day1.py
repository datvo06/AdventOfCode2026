from collections import Counter
lines = []
with open("./day1_input", 'r') as f:
    lines = f.readlines()

all_ids = [int(l) for l in lines]
counted = Counter(all_ids)
counted_sorted = list(sorted(counted, key=lambda x: counted[x], reverse=True))
print(counted_sorted[0]*counted_sorted[1]*counted_sorted[2])
print(counted_sorted[-1]*counted_sorted[-2]*counted_sorted[-3])
