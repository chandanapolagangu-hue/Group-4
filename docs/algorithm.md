Algorithm: Graph-Based Backtracking for Pegs

Step 1: Construct the Board Graph
        1.1 Generate all valid positions (r,c) in 7 x 7 grid where 2<=r<=4 or 2<=c<=4.
        1.2 Initialize an empty list jumps to store all possible jumps.
        1.3 For every valid cells (r,c), consider all the four directions: left, right, down and up
              1.3.1 Calculate the adjacent position over and destination position to.
              1.3.2 If both over and to are valid cells, add the jump (from, over, to) to jumps.
