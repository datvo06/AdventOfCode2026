grid = open("day9_input", "r").readlines()
orig_grid : list[list[str]] = [list(r.strip()) for r in grid]
m, n = len(grid), len(orig_grid[0])
print(m, n)

# # is an obstuction
# . is damaged trace, you can put anything there
# | vertical trace: above and below., 2
# - horizontal: left and right, 3
# F: below, right, 5
# 7: below left, 7
# L: above right, 11
# J: above left, 13

prices = {
    '#': 0,
    '.': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


# First, exactly two direction.
# Trace has to be consistent.
# Estimate how long new mainboard will take to print by adding up the print time
# print time = base print time * position factor
# position factor = i + j * 1000 + 1


# ... Honestly this seems like a backtracking problem, but normal backtracking 
# would blow things up, so better be tail recursion or stack, sort of
stack = []
possible_choices = set(['|', '-', 'F', '7', 'L', 'J'])
down = set(['|', 'F', '7'])
up = set(['|', 'L', 'J'])
left = set(['7', 'J', '-'])
right = set(['F', 'L', '-'])

def calc_choices(i, j):
    global possible_choices
    if orig_grid[i][j] != '.':
        return set(orig_grid[i][j])
    choices = possible_choices.copy()
    if i == 0 or (i > 0 and curr_grid[i-1][j] not in (down | {'.'})):
        choices -= up
    if i > 0 and curr_grid[i-1][j] in down:
        choices &= up
    if j == 0 or (j > 0 and curr_grid[i][j-1] not in (right | {'.'})):
        choices -= left
    if j > 0 and curr_grid[i][j-1] in right:
        choices &= left
    if i == m - 1 or (i < m - 1 and curr_grid[i+1][j] not in (up | {'.'})):
        choices -= down
    if i < m - 1 and curr_grid[i+1][j] in up:
        choices &= down # must have down
    if j == n - 1 or (j < n - 1 and curr_grid[i][j+1] not in (left | {'.'})): # No right relation
        choices -= right
    elif j < n - 1 and curr_grid[i][j+1] in left:
        choices &= right
    return choices


# pt 1. actually figured out this part later than part 2...
curr_grid = [r[:] for r in orig_grid]
changes = 1
while changes:
    changes = 0
    for i in range(m):
        for j in range(n):
            if curr_grid[i][j] != '.':
                continue
            choices = calc_choices(i, j)
            if len(choices) == 1:
                curr_grid[i][j] = list(choices)[0]
                orig_grid[i][j] = list(choices)[0]
                changes += 1
print('\n'.join(''.join(r) for r in curr_grid))
print('\n')

def calc_price():
    global curr_grid
    m, n = len(curr_grid), len(curr_grid[0])
    price = 0
    for i in range(m):
        for j in range(n):
            price += (1 + i + j * 1000)* prices[curr_grid[i][j]]
    return price
print(calc_price())



# pt 2.
best_price = float("inf")
best_grid = None


# Realized later it was supposed to be just single loop
U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
ports = {
    '|': (U, D), '-': (L, R),
    'F': (D, R), '7': (D, L),
    'L': (U, R), 'J': (U, L),
}
trace_count = sum(tile != '#' for row in curr_grid for tile in row)

def closes_short_loop(i, j, tile):
    di, dj = ports[tile][0]  # either direction works
    r, c = i + di, j + dj
    length = 1  # count the candidate tile

    while (r, c) != (i, j):
        if not (0 <= r < m and 0 <= c < n):
            return False

        steps = ports.get(curr_grid[r][c], ())
        incoming = (-di, -dj)
        if incoming not in steps:
            return False  # includes reaching an unassigned '.'

        # Enter through one connection and leave through the other.
        di, dj = steps[1] if steps[0] == incoming else steps[0]
        r += di
        c += dj
        length += 1

    return length < trace_count

def part2_choices(i, j):
    choices = calc_choices(i, j)
    if orig_grid[i][j] != '.':
        return choices
    return {tile for tile in choices if not closes_short_loop(i, j, tile)}

while True:
    if len(stack) == m * n:
        price = calc_price()
        if price < best_price:
            best_price = price
            best_grid = [row[:] for row in curr_grid]
    else:
        i, j = divmod(len(stack), n)
        choices = part2_choices(i, j)
        if choices:
            tile = min(choices, key=prices.get)
            curr_grid[i][j] = tile
            stack.append(tile)
            continue

    # A dead end and a completed grid both lead here, we can backtrack either way
    while stack:
        previous = stack.pop()
        i, j = divmod(len(stack), n)

        if orig_grid[i][j] != '.':
            continue

        curr_grid[i][j] = '.'
        remaining = {
            tile for tile in part2_choices(i, j)
            if prices[tile] > prices[previous]
        }
        if remaining:
            tile = min(remaining, key=prices.get)
            curr_grid[i][j] = tile
            stack.append(tile)
            break
    else:
        break  # Exhausted the stack and every alternative.

if best_grid is None:
    raise ValueError("No valid completion")

print('\n'.join(''.join(row) for row in best_grid))
print(best_price)
