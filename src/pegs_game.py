
# 7x7 cross board (33 holes)
cells = [(r, c) for r in range(7) for c in range(7)
         if 2 <= r <= 4 or 2 <= c <= 4]
idx = {p: i for i, p in enumerate(cells)}

# every possible jump: (mask of a,b,c, mask of a,b)
moves = []
for r, c in cells:
    for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        b, t = (r + dr, c + dc), (r + 2*dr, c + 2*dc)
        if b in idx and t in idx:
            ab = 1 << idx[(r, c)] | 1 << idx[b]
            moves.append((ab | 1 << idx[t], ab))

dead = set()   # states known to have no solution

def dfs(state, path):
    if bin(state).count("1") == 1:
        return path
    if state in dead:
        return None
    for full, ab in moves:
        if state & full == ab:          # a, b filled, c empty
            result = dfs(state ^ full, path + [state ^ full])
            if result:
                return result
    dead.add(state)
    return None

start = (1 << len(cells)) - 1 ^ (1 << idx[(3, 3)])   # centre empty
solution = dfs(start, [start])
print(len(solution) - 1 if solution else "no solution")   # 31 moves
