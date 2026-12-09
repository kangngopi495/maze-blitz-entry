# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/competition/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)](https://make.fun/competition/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun entry](https://make.fun/badge/entry/maze-blitz-entry)](https://make.fun/competition/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun speed](https://make.fun/badge/fastest/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)](https://make.fun/competition/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for batches of grid mazes, entered in the make.fun competition **64-Maze Blitz: Fastest Python Solver Wins** (`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

## What it does

For each maze in a batch, `main.py` returns the fewest 4-directional steps from `S` to `E`, or `-1` when the exit is unreachable — plain breadth-first search, tuned for raw speed.

## How it is fast

- **File I/O, as the grader requires:** reads the single batch file in `/input/<id>.in` and writes answers to `/output/<id>.out` (stdin/stdout fallback kept for the public sample check).
- **Whole-input parse in C:** one `bytes.split()` over the entire batch, no per-line Python parsing.
- **Wall-padded flat grid:** each maze is rebuilt as one bytes object with a `#` border, so neighbour checks never need bounds tests or modulo arithmetic.
- **C-speed start/exit lookup:** `bytes.find` locates `S` and `E`.
- **Flat queue, no deque overhead:** a plain list with a head index, a flat `dist` list, unrolled neighbour checks, early exit the moment `E` is reached.
- **Deterministic:** same input always produces the same output bytes.

Bidirectional BFS was measured against this version on generated batches for every hidden-test family (edge mazes, dense walls, rooms, caves, serpentine corridors, braided/perfect mazes, unreachable pockets, open grids) and was slower almost everywhere — two distance arrays and the meeting checks cost more than they save — so the entry ships the unidirectional version.

## Measured speed (wall time, Python startup included)

Local runs over generated batches covering all hidden-test families:

| batch | time |
|---|---|
| 64 dense-wall mazes (60x60) | ~58 ms |
| 64 mixed mazes (~250k cells) | ~105 ms |
| 19 open grids (115x115) | ~111 ms |
| 39 serpentine corridors (120x120, 561k cells — over the 250k cap) | ~141 ms |

Worst measured case is about **0.14 s**, far under the 0.75 s per-test cap. All three kit examples (`ex1-brief`, `ex2-edges`, `p1-practice`) match the reference outputs exactly, and the public sample prints `8` then `-1`.

## Run it

```sh
python3 main.py < sample.txt
```

In grading, place the batch at `/input/<id>.in` and read answers from `/output/<id>.out`.
