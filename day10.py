from collections import deque
from os import WCOREDUMP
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
all_r_pos: dict[int, set] = {i: set() for i in range(len(regions))}
all_S_pos: dict[int, set] = {i: set() for i in range(len(regions))}

for idx in range(len(regions)):
    grid = regions[idx]
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '@':
                all_r_pos[idx].add((i, j))
            elif grid[i][j] == 'S':
                all_S_pos[idx].add((i, j))

def shortest_path(idx, i: tuple[int, int], j: tuple[int, int]):
    global cache
    # This is quite inefficient if we would want to calculate all the shortest path from all different starting points
    # Maybe we can change q to be a prefix instead of a single point later
    q = deque([(i, [])])
    m, n = len(regions[idx]), len(regions[idx][0])
    while (i, j) not in cache[idx] and q:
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
def backtrack(idx, mat, curr: list[tuple[int, int]]):
    global min_cost
    m, n = len(mat), len(mat[0])
    if len(curr) == m:
        cost = sum(mat[c[0]][c[1]] for c in curr)
        if min_cost[idx] == -1 or min_cost[idx] > cost:
            min_cost[idx] = cost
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
c = 1
for _c in min_cost:
    c *= _c
print(c)
