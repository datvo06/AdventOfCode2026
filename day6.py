from collections import defaultdict, deque
from itertools import product

lines = open("day6_input", "r").readlines()
# rambling...
# 7-8 means 7 is connected to 8
# 6-9,8 means 6 is connected to 9, 8
# ...
# First part seems to be a topological sort. but we don't start with degree 0.
conns: dict[int, set] = defaultdict(set)
for l in lines:
    lhs, rhs = l.split("-")
    i = int(lhs)
    js = [int(j) for j in rhs.split(",")]
    for j in js:
        conns[i].add(j)
        conns[j].add(i)

# Suspecting conns will be reused in the pt2
curr_conns = {node: neighbors.copy() for node, neighbors in conns.items()}
sorted_nodes = []
while curr_conns:
    i = min(curr_conns, key=lambda x: len(curr_conns[x]))
    all_is = [_i for _i in curr_conns if len(curr_conns[_i]) == len(curr_conns[i])]
    for i in all_is:
        sorted_nodes.append(i)
        for j in curr_conns[i]:
            curr_conns[j].remove(i)
        del curr_conns[i]

print(sorted_nodes[-1])
## PT2
# ID 1 is hardcoded at 47,30
# ID 2 is hardcoded at 29,59
# ID 3 is hardcoded at 56,35
# And then we have to solve the grid such that these 3 lines up
# We may just need to triangulages between cornders.

def distances(graph, start):
    # basic bfs-based dist
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


def part2(conns : dict[int, set]):
    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    # Corners are ones with degree 2, or just 4 first nodes
    a, *other_corners = [node for node in conns if len(conns[node]) == 2]
    da = distances(conns, a)
    # minimum distance from one corner to another
    # is the widtth
    b = min(other_corners, key=da.get)
    db = distances(conns, b)
    w = da[b]

    def local(node):
        x = (da[node] - db[node] + w) // 2
        return x, da[node] - x

    # Measure displacements from ID 1
    x0, y0 = local(1)
    anchor_x, anchor_y = anchors[1]

    for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
        def world(node):
            x, y = local(node)
            dx, dy = x - x0, y - y0
            if swap:
                dx, dy = dy, dx
            return anchor_x + sx * dx, anchor_y + sy * dy

        if all(world(node) == pos for node, pos in anchors.items()):
            return world(2026)

    raise ValueError("No grid orientation matches the anchors.")


x, y = part2(conns)
print(f"{x},{y}")
