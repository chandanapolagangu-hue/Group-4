## 2. Backtracking solution

Backtracking is a depth-first search on the state graph:

1. If the board has one peg, the goal is reached.
2. Otherwise pick an outgoing edge (a legal jump) and move to the next node.
3. If that node leads to a dead end, undo the jump and try the next edge.
4. If every edge fails, mark the node as dead so it is not explored again.

### Example (5 holes in a row, `1` = peg, `0` = empty)

```
        01101            start
       /     \
  10001       00011
 dead end       |
 (backtrack)  00100      goal
```

### Pseudocode

```
solve(v):
    if pegs(v) == 1: return true
    if v in dead:    return false
    for each edge (v -> u):
        make the jump
        if solve(u): record the jump; return true
        undo the jump               // backtrack
    add v to dead
    return false
```

### Code (Python)

```python
# 33-hole cross board
cells = [(r, c) for r in range(7) for c in range(7) if 2 <= r <= 4 or 2 <= c <= 4]

# every possible jump as (from, over, to)
jumps = []
for r, c in cells:
    for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        over, to = (r + dr, c + dc), (r + 2 * dr, c + 2 * dc)
        if over in cells and to in cells:
            jumps.append(((r, c), over, to))

dead = set()   # boards already known to fail
path = []      # jumps chosen so far

def solve(pegs):
    if len(pegs) == 1:                      # goal node
        return True
    state = frozenset(pegs)
    if state in dead:                       # seen before
        return False
    for a, b, c in jumps:                   # outgoing edges
        if a in pegs and b in pegs and c not in pegs:
            pegs -= {a, b}; pegs.add(c)     # make the jump
            path.append((a, c))
            if solve(pegs):
                return True
            path.pop()                      # backtrack
            pegs.remove(c); pegs |= {a, b}
    dead.add(state)
    return False

start = set(cells) - {(3, 3)}
if solve(start):
    for i, (a, c) in enumerate(path, 1):
        print(f"{i:2}. {a} -> {c}")
else:
    print("No solution")
```
