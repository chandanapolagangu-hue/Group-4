DAA CASE STUDY PROJECT

Pegs (Peg Solitaire) as a Graph

Working of the game

A peg jumps over a neighbouring peg (horizontally or vertically) into an empty hole. The jumped peg is removed. The goal is to leave exactly one peg.

The board used here is the 33-hole cross, starting with only the centre empty.

1. Graph model
Board graph (shape of the board)
Node: one hole
Edge: joins two holes that are next to each other (horizontally or vertically)
Type: undirected, 33 nodes

This shows where pegs can move. A jump uses three holes in a straight line.

State graph (progress of the game)
Node: one arrangement of pegs on the whole board
Edge: one legal jump from one arrangement to the next
Start node: all holes filled except the centre
Goal node: any arrangement with one peg
Type: directed (a jump cannot be reversed) and acyclic (each jump removes a peg)

The state graph is a DAG (Directed Acyclic Graph).
