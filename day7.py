# Lava flow, name seems fun!
# location describes a set of 2D locations
# X is at ...
# X is -,+.....from ...
# Z is betwee X and Y

# Seems like we need to solve a system of equation
# Unless we could just propagate through BFS the edge, but unsure if we would get some edge case
# Let's try BFS.
IS_FROM, IS_BETWEEN = 1, 2
lines = open("day7_input", "r").readlines()
facts: list = []
coords : dict[str, tuple[float, float]] = dict()
for l in lines:
    if "is at" in l:
        lhs, rhs = l.split(" is at ")
        strx, stry = rhs.split(",")
        x, y = int(strx), int(stry)
        coords[lhs] = (x, y)
    elif "is between" in l:
        lhs, rhs = l.split(" is between ")
        X, Y = rhs.split(" and ")
        Y = Y[:-1]
        facts.append((IS_BETWEEN, lhs, X, Y))
    else:
        lhs, rhs = l.split(" is ")
        delta, target = rhs.split(" from ")
        target = target[:-1]
        deltax, deltay = delta.split(",")
        x, y = int(deltax), int(deltay)
        facts.append((IS_FROM, lhs, target, x, y))

# It's bfs in somesense...
# pt1.
while "SHOVEL" not in coords: # or "X" not in coords: --> This doesn't work
    i = 0
    while i < len(facts):
        fact = facts[i]
        if fact[0] == IS_FROM and fact[2] in coords:
            coords[fact[1]] = (coords[fact[2]][0] + fact[3],
                               coords[fact[2]][1] + fact[4])
            facts.pop(i)
        elif fact[0] == IS_BETWEEN and fact[2] in coords and fact[3] in coords:
            coords[fact[1]] = ((coords[fact[2]][0] + coords[fact[3]][0]) / 2,
                               (coords[fact[2]][1] + coords[fact[3]][1]) / 2)

            facts.pop(i)
        else:
            i += 1
    print(len(facts))


print(coords["SHOVEL"])
# ... Seems like we need equation system elimination after all.
# I'll just use sympy
from sympy import Symbol, linsolve

def solve_axis(axis):
    equations = [Symbol(name) - xy[axis] for name, xy in coords.items()]

    for fact in facts:
        kind, a, b, *rest = fact
        if kind == IS_FROM:
            equations.append(Symbol(a) - Symbol(b) - rest[axis])
        elif kind == IS_BETWEEN:
            c = rest[0]
            equations.append(2 * Symbol(a) - Symbol(b) - Symbol(c))
        # IS_EXTRAPOLATE is already implied by the midpoint equation.

    names = {Symbol("X"), Symbol("SHOVEL")}
    for eq in equations:
        names.update(eq.free_symbols)
    variables = sorted(names, key=str)

    solutions = linsolve(equations, variables)
    if not solutions:
        raise ValueError("The parsed clues contradict each other.")
    return dict(zip(variables, next(iter(solutions))))

xs, ys = solve_axis(0), solve_axis(1)
for name in ("SHOVEL", "X"):
    point = Symbol(name)
    print(f"{name}: {xs[point]},{ys[point]}")
