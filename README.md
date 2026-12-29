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

<div align="center">

# 🔵 Pegs (Peg Solitaire) as a Graph

**A Design and Analysis of Algorithms (DAA) Case Study**

[The Game](#-the-game) • [Graph Model](#-graph-model) • [A Valid Move](#-a-valid-move)

</div>

---

## 🎯 The Game

This project models **Pegs**, from Simon Tatham’s puzzle collection, using graph theory.

- A peg jumps over a neighbouring peg, **horizontally or vertically**, into an empty hole.
- The jumped peg is **removed**.
- The goal is to leave **exactly one peg**.

> [!NOTE]
> The board used here is the **33-hole cross**, starting with only the centre empty.

---

## 🧩 Graph Model

The game is described by two different graphs.

### 1️⃣ Board Graph: the shape of the board

<p align="center">
  <img src="images/board_graph.png" alt="Board graph of the 33-hole cross" width="500">
</p>

| Component | Meaning |
|:--|:--|
| **Node** | One hole |
| **Edge** | Joins two holes that are next to each other |
| **Type** | Undirected |
| **Size** | 33 nodes, 52 edges |

This graph shows where pegs can move. A jump uses three holes in a straight line.

**Properties:** simple, connected, planar and bipartite. Degrees range from 2 to 4, the diameter is 8 and the radius is 4.

### 2️⃣ State Graph: the progress of the game

| Component | Meaning |
|:--|:--|
| **Node** | One arrangement of pegs on the whole board |
| **Edge** | One legal jump from one arrangement to the next |
| **Start node** | All holes filled except the centre |
| **Goal node** | Any arrangement with one peg |
| **Type** | Directed Acyclic Graph (DAG) |

> [!IMPORTANT]
> The graph is **directed** because a jump cannot be reversed, and **acyclic** because each jump removes a peg.

Solving the puzzle means finding a path from the start node to a goal node. Every such path has exactly **31 edges**.

---

## ↪️ A Valid Move

<p align="center">
  <img src="images/valid_move.png" alt="A jump from hole 0 over hole 3 into hole 8" width="750">
</p>

In this mid-game position, the peg at hole **0** jumps over the peg at hole **3** into the empty hole **8**. The peg count drops from **22 to 21**. In the state graph, this move is a single directed edge.
