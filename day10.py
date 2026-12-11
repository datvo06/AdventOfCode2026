from collections import deque
from typing import Optional
from functools import lru_cache
# Navigate 
# regions separated by blank lines
# path: ., crystal: #, robots: @, shelters: S

# Fewest instructions required to send all robots to shelters
# Robots can only occupy a shelter.
# Let's find shortest path from all to all, djisktra
all_inps = open("day10_input", "r").readlines()
regions: list[list[list[str]]] = [[]]
for l in all_inps:
    if l == '\n':
        regions.append([])
    else:
        regions[-1].append(list(l.strip()))

cache: list[dict[tuple[tuple[int, int], tuple[int, int]], list[str]]] = [{} for _ in range(len(regions))]
all_r_pos: dict[int, list] = {i: list() for i in range(len(regions))}
all_S_pos: dict[int, list] = {i: list() for i in range(len(regions))}

for idx in range(len(regions)):
    grid = regions[idx]
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '@':
                all_r_pos[idx].append((i, j))
            elif grid[i][j] == 'S':
                all_S_pos[idx].append((i, j))

def shortest_path(idx, i: tuple[int, int], j: tuple[int, int]):
    global cache
    # This is quite inefficient if we would want to calculate all the shortest path from all different starting points
    # Maybe we can change q to be a prefix instead of a single point later
    q = deque([(i, [])])
    m, n = len(regions[idx]), len(regions[idx][0])
    while q:
        for _ in range(len(q)):
            curr_node, dirs = q.popleft()
            if (i, curr_node) not in cache[idx]:
                cache[idx][i, curr_node] = dirs[:]
                y, x = curr_node
                for y_, x_, d in [(y-1, x, 'U'), (y+1, x, 'D'), (y, x-1, 'L'), (y, x+1, 'R')]:
                    if 0 <= y_ < m and 0 <= x_ < n and regions[idx][y_][x_] != '#':
                        q.append(((y_, x_), dirs[:] + [d]))
    if (i, j) not in cache[idx]:
        cache[idx][i, j] = ['N'] * m * n
    return cache[idx][i, j]


min_cost : list[int] = [-1] * len(regions)
min_asign : list[Optional[list[tuple[int, int]]]] = [None] * len(regions)
def backtrack(idx, mat, curr: list[tuple[int, int]]):
    global min_cost
    m, n = len(mat), len(mat[0])
    if len(curr) == m:
        cost = sum(mat[c[0]][c[1]] for c in curr)
        if min_cost[idx] == -1 or min_cost[idx] > cost:
            min_cost[idx] = cost
            min_asign[idx] = curr[:]
        return 
    # backtrack
    i = len(curr)
    js = [j for j in list(range(n)) if not any(c[1] == j for c in curr) and mat[i][j] != float('inf')]
    for j in js:
        backtrack(idx, mat, curr[:] + [(i, j)])


for idx, grid in enumerate(regions):
    mat = [[0] * (len(all_S_pos[idx])) for _ in range(len(all_r_pos[idx]))]
    m, n = len(mat), len(mat[0])
    print(m, n)
    for i, r in enumerate(all_r_pos[idx]):
        for j, S in enumerate(all_S_pos[idx]):
            mat[i][j] = len(shortest_path(idx, r, S)) if (not shortest_path(idx, r, S)[0] == 'N') else float('inf')
    backtrack(idx, mat, [])
    print(min_cost[idx])
    # [print(cache[idx][all_r_pos[idx][i], all_S_pos[idx][j]], '\n') for i, j in min_asign[idx]]
c = 1
for _c in min_cost:
    c *= _c
print(c)

# Pt 2. 

# Let's start with just BFS, simple
d_map = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
@lru_cache(maxsize=None)
def shortest_path_boardcast(idx):
    global new_cache

    def step(poss, d):
        dy, dx = d_map[d]
        front_first = reversed(poss) if d in ('D', 'R') else poss
        seen = set()

        for y, x in front_first:
            ny, nx = y + dy, x + dx
            if (0 <= ny < m and 0 <= nx < n
                    and regions[idx][ny][nx] != '#'
                    and (ny, nx) not in seen):
                seen.add((ny, nx))
            else:
                seen.add((y, x))

        return tuple(sorted(seen))
    q = deque([tuple(sorted(all_r_pos[idx]))])
    visited = set([q[0]])
    m, n = len(regions[idx]), len(regions[idx][0])
    depth = 0
    shelters = set(all_S_pos[idx])
    while q:
        for _ in range(len(q)):
            poss = q.popleft()
            if all(p in shelters for p in poss):
                return depth
            for d in d_map:
                new_poss = step(poss, d)
                if new_poss in visited:
                    continue
                visited.add(new_poss)
                q.append(new_poss)
        depth += 1
    return float('inf')

tot_cost = 1
for idx, region in enumerate(regions):
    cost = shortest_path_boardcast(idx)
    print(cost)
    tot_cost *= cost
print(tot_cost)
