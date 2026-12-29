# 33-Hole Cross Board Peg Solitaire

## 1. Problem Description

The 33-Hole Cross Board Peg Solitaire is a single-player puzzle played on a cross-shaped board containing 33 holes.

- Initially, 32 holes contain pegs.
- The centre hole is left empty.
- A peg can jump over an adjacent peg into an empty hole.
- The jumped peg is removed from the board.
- Jumps are allowed horizontally and vertically.
- The objective is to reduce the board to exactly one remaining peg.

## 2. Algorithm Used

This problem is solved using three techniques:

1. **State Space Search:** Each board configuration represents a state, and each valid jump represents a transition between states.
2. **Backtracking:** The algorithm explores possible jumps. If a sequence does not lead to a solution, it reverses the previous move and tries another possibility.
3. **Memoization:** Previously explored unsuccessful states are stored in a set called `dead` to avoid repeatedly exploring the same configurations.

## 3. Working of the Algorithm

### Step 1: Board Representation

The board is represented using a 7 × 7 grid. Only the positions belonging to the cross-shaped board are considered valid.

```python
cells = [(r, c) for r in range(7) for c in range(7)
         if 2 <= r <= 4 or 2 <= c <= 4]
```

This produces 33 valid positions.

### Step 2: Generating Possible Jumps

All possible horizontal and vertical jumps are generated.

Each jump is represented as:

`(from, over, to)`

Where:

- `from` – Starting position of the jumping peg.
- `over` – Position of the peg being jumped over.
- `to` – Destination position.

### Step 3: State Representation

Each board configuration represents a state.

- A position containing a peg is occupied.
- A position without a peg is empty.

The `frozenset()` function creates an immutable representation of the current state, allowing it to be stored in the `dead` set.

### Step 4: Backtracking

The algorithm checks whether a jump is valid:

- The starting position must contain a peg.
- The middle position must contain a peg.
- The destination position must be empty.

If the jump is valid, the algorithm:

1. Removes the starting peg.
2. Removes the jumped peg.
3. Places a peg in the destination.
4. Recursively explores the new state.

If the recursive call fails, the previous board configuration is restored. This is the backtracking step.

### Step 5: Goal Condition

The algorithm terminates successfully when only one peg remains.

```python
if len(pegs) == 1:
    return True
```

## 4. Time Complexity Analysis

Let:

- `n` = Number of holes in the board.
- `J` = Number of possible directed jumps.
- `S` = Number of distinct states explored.

### Number of Possible States

Each hole has two possible conditions:

- Occupied by a peg (1).
- Empty (0).

Therefore, the maximum number of possible board configurations is:

\[
2^n
\]

Not all configurations are necessarily reachable through legal jumps.

### Processing Each State

For every state, the algorithm checks all possible jumps. This requires `O(J)` time.

Creating the `frozenset` representation can require up to `O(n)` time.

Therefore, a general upper bound for the total time complexity is:

\[
T(n) = O((J+n) \times 2^n)
\]

Since each hole can generate at most four directional jump candidates, `J = O(n)`. Thus:

\[
\boxed{O(n \times 2^n)}
\]

**Justification:** Memoization ensures that each unsuccessful state is fully explored at most once. For each explored state, the algorithm constructs a state representation and checks the possible jumps. The number of possible states is bounded by `2^n`.

## 5. Space Complexity Analysis

The algorithm uses memory for the following components:

| Component | Purpose | Space Complexity |
|---|---|---|
| `cells` | Stores valid board positions | O(n) |
| `jumps` | Stores possible jumps | O(J) |
| `dead` | Stores previously explored unsuccessful states | O(n × 2ⁿ) |
| `path` | Stores the current sequence of jumps | O(n) |
| Recursion stack | Stores recursive function calls | O(n) |

### Overall Space Complexity

The `dead` set dominates the memory requirement because it can store up to `2^n` states, with up to `n` positions represented in each state.

Therefore:

\[
\boxed{O(n \times 2^n)}
\]

## 6. Complexity for the 33-Hole Board

For this implementation:

| Parameter | Value |
|---|---:|
| Board dimensions | 7 × 7 |
| Valid holes | 33 |
| Initial pegs | 32 |
| Initial empty holes | 1 |
| Possible directed jumps | 76 |
| Maximum jumps to reach the goal | 31 |

The maximum number of theoretically possible board configurations is:

\[
2^{33} = 8,589,934,592
\]

This is an upper bound. It is not the actual number of reachable or explored states.

### Final Complexity

| Type | Complexity |
|---|---|
| Time Complexity | O(n × 2ⁿ) |
| Space Complexity | O(n × 2ⁿ) |

Here, `n` represents the number of valid holes.

## 7. Advantages of the Approach

- Backtracking explores different possible move sequences.
- Memoization avoids repeatedly exploring unsuccessful states.
- State Space Search provides a systematic representation of board configurations.
- The algorithm can be adapted to other board configurations by modifying the board representation.

## 8. Conclusion

The 33-Hole Cross Board Peg Solitaire problem is solved using State Space Search combined with Backtracking and Memoization.

Each valid jump generates a new board configuration. The algorithm continues exploring possible configurations until it reaches the goal state containing exactly one peg.

Memoization improves the search process by storing previously explored unsuccessful states and preventing redundant exploration.
