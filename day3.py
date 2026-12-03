# Q: find all squares 
mat = open("day3_input", "r").readlines()
m, n = len(mat), len(mat[0])
# Brute force:
nsquares = 0
for i, r in enumerate(mat):
    for j in range(0, n):
        mlen = min([m - i, n - j])
        if mat[i][j] != '#':
            continue
        for l in range(1, mlen):
            if mat[i][j] == '#' and mat[i+l][j] == '#' and\
                    mat[i][j+l] == '#' and\
                    mat[i+l][j+l] == '#':
                        nsquares += 1
print(nsquares)

# Part 2
## How to quickly identify squares?
## We could do brute force with some cut down
## First, the mlen rule should still hold?? No 2nd input is counter example.
## Let's do some filtering. 
## First, for the top one, the starting vertex to the second one, the second one should always be on the lower right side... Maybe that's enough.
nsquares = 0
for i, r in enumerate(mat):
    for j in range(0, n):
        if mat[i][j] != '#':
            continue
        for i_prime in range(i, m):
            for j_prime in range(j+1, n):
                if (i, j) == (i_prime, j_prime):
                    continue
                if mat[i_prime][j_prime] != '#':
                    continue
                # Start searching for square
                dr, dc = i_prime-i, j_prime-j
                if i_prime + dc >= m or j_prime-dr < 0 or i_prime+dc-dr < 0 or j_prime -dc-dr < 0:
                    continue
                # Rotate this, next one should be
                # dc, -dr
                if mat[i_prime+dc][j_prime-dr] != '#':
                    continue
                # Then, -dr, -dc
                if mat[i_prime+dc-dr][j_prime-dc-dr] == '#':
                    nsquares += 1
                    print(i, j, dr, dc)
print(nsquares)
# This is still O(N^4) at worse case. Wonder if we can do better.? 
