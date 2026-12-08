from functools import lru_cache
from collections import defaultdict
from math import isqrt
# seed + parameter + lengtth, generate password
lines = open("day8_input", "r").readlines()
orig_seed, ps, pl = "", 0, 0
for l in lines:
    l = l.strip()
    if "Seed: " in l:
        orig_seed = l.split("Seed: ")[1]
    if "Password start: " in l:
        ps = int(l.split("Password start: ")[1])
    if "Password length: " in l:
        pl = int(l.split("Password length: ")[1])

i = 0
seed = list(orig_seed)
while len(seed) < ps + pl + 1:
    seed = seed + seed[i:2*i+1][::-1]
    i += 1
seed = ''.join(seed)
print(seed[ps-1:ps+pl-1])

# Pt 2
# 100_000_000_000_000 is a big number
# Is there a general formula so that we just need to calculate the password at its exact location, or 
# at a faster pace?
# Think about it S, S + 1, S + 1 + 2, S + 1 + 2 + 3, 
#                S + 1 + ... + S
# l_i = S + (i) * (i+1) / 2
# From this, we could calculate which i
# if we have l_i, can we find i ? 
# Lazy: bsearch
# Not lazy: math
# i*i + i + S = l_i
# And then what happens after? 
# If we know which i, we could know where we are reading, we could trace it backward

S = len(orig_seed)
@lru_cache(maxsize=None)
def get_i(k: int):
    global S
    d = k - S
    i = (1 + isqrt(1 + 8*d)) // 2
    return i

assert get_i(len(orig_seed) + 1 + 2 + 2) == 3, print(get_i(len(orig_seed) + 1  +2 + 3))

# Whether to cache or not? Maybe
@lru_cache(maxsize=None)
def backward(idx) -> str:
    if idx < len(orig_seed):
        return orig_seed[idx]
    i = get_i(idx)
    # Where does idx come from then
    rem = (S + i*(i+1)//2) - idx
    source_idx = (i - 1) + (rem - 1)
    return backward(source_idx)

assert all(backward(k) == char for k, char in enumerate(seed))
substr = ''.join(backward(i) for i in range(
    ps-1+100_000_000_000_000, ps+pl-1+100_000_000_000_000))
print(substr)
