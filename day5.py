from functools import lru_cache
from os import chown
# first glance intuition: seems a bit like state machine.
l = open("day5_input", "r").readlines()[0]

def octal(n: int) -> int:
    digits = []
    while n > 0:
        digits.append(n % 8)
        n -= digits[-1]
        n = int(n / 8)
    if not digits:
        return 0
    strdigits = [str(c) for c in digits]
    return int(''.join(strdigits[::-1]))

assert octal(123) == 173
assert octal(173) == 255

def calc(val, c):
    if c.startswith("*"):
        val *= int(c[1:])
    elif c.startswith("/"):
        val = int(val / int(c[1:]))
    elif "->" in c:
        lval, rval = c.split("->")
        val = int(str(val).replace(lval, rval))
    elif c == "oct":
        val = octal(val)
    elif c == "bksp":
        val = int(val / 10)
    else:
        val = val * 10 + int(c)
    return val

mval = 0
all_ops = [o[1:-1] if not o.endswith('\n') else o[1:-2] for o in l.split(" ") if o != '']
seen = set()
def backtrack(cs, val=0, rem=3):
    global mval
    if rem == 0:
        if val not in seen:
            seen.add(val)
            mval += val
            return 
        return 
    for i in range(len(cs)):
        c = cs[i]
        new_val = calc(val, c)
        backtrack(cs, new_val, rem-1)
backtrack(all_ops)
print(mval)

# pt2
# If we blindly backtracking, we can go infinite.
# We can instead have a dynamic programming rule
# The rule is stated as: 
# if l is a segment, and let the seen values of l to be S
# then l' is a segment that is larger than l (superset), then all values produced by l' would encapsulate l
# for all path in l, exists a path in l'
# If we do that, then we could take the existing seen paths, and then adding some operations to it.
# The problem is operations can span infinite length
# Maybe it's simpler. If we already seen the number, we don't need to explore that twice.
frontier = {0}
mval, seen = 0, set()
while frontier:
    next_frontier = set()
    for val in frontier:
        for op in all_ops:
            new_val = calc(val, op)
            if new_val >= 10_000 or new_val in seen:
                continue
            seen.add(new_val)
            next_frontier.add(new_val)
    frontier = next_frontier
print(sum(seen))
