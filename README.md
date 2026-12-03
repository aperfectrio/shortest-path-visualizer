# Grid-Based Shortest Path Visualizer

A Python team project for finding paths through a 2D grid and, as integration work progresses, visualizing how shortest-path algorithms explore it.

## Objective and scope

The project demonstrates how the least-cost route through a grid can differ from the route with the fewest steps.

- **BFS** is planned for grids where every move has equal cost.
- **Dijkstra** is implemented for grids with positive weighted terrain costs.
- **A\*** is outside the agreed primary scope.

## Current repository structure

```text
shortest-path-visualizer/
├── algorithms/
│   └── dijkstra.py
├── data_structures/
│   ├── min_heap.py
│   └── priority_queue.py
├── tests/
│   └── test_dijkstra.py
├── AGENTS.md
├── MEMBER2_HANDOVER.md
├── PROJECT_HANDOFF.md
├── README.md
└── .gitignore
```

Python `__pycache__` folders may appear after running code. They are generated files, ignored by Git, and do not need to be committed.

## Implemented algorithms and data structures

- `data_structures/min_heap.py`: custom list-backed MinHeap with insert, extract-min, peek, and empty-check operations.
- `data_structures/priority_queue.py`: PriorityQueue wrapper storing `(priority, item)` pairs using the custom MinHeap.
- `algorithms/dijkstra.py`: weighted-grid Dijkstra using orthogonal movement and the custom PriorityQueue. It tracks tentative distances, predecessors, and settled cells, skips outdated queue entries, and reconstructs a least-cost path.
- `tests/test_dijkstra.py`: six `unittest` cases for a normal route, a cheaper weighted detour, an unreachable goal, start equal to goal, wall avoidance, and a single-row grid. All six tests have previously passed in the developer's local Python environment.

No BFS, shared grid model, GUI, or terrain editor source files are currently present in this repository snapshot. Their implementation status is not inferred from team assignments.

## Grid interface used by Dijkstra

The shared interface remains proposed and needs confirmation by the team:

```python
dijkstra(grid, start, goal)
```

- `grid` is a rectangular 2D list.
- `start` and `goal` are `(row, column)` tuples.
- Positive numeric cell values are traversable and are charged when entered.
- `"#"` marks a blocked cell.
- Movement is orthogonal: up, down, left, right.
- The starting cell's cost is not charged.

The function returns a dictionary with `path`, `visited`, and `cost`. An unreachable goal has an empty path and `cost` set to `None`. Confirm this contract with the grid/BFS and GUI/terrain owners before integration.

## Requirements and setup

Python 3 is required. The current implementation and tests use only the Python standard library; no third-party packages are required. Install Python 3 and verify it is available on the command line with `python --version`. On Windows, `py --version` is an alternative.

Run the Dijkstra example from the repository root:

```powershell
python -m algorithms.dijkstra
```

Run the unit tests from the repository root:

```powershell
python -m unittest discover -s tests -v
```

The algorithm modules can also be imported from the project root, for example:

```python
from algorithms.dijkstra import dijkstra
```

## Team contributions

| Member | Responsibility from the project plan |
|---|---|
| Member 1 | Grid representation and BFS |
| AHAMMED TANIM (Member 2) | Dijkstra, custom MinHeap, PriorityQueue, and Dijkstra tests |
| Member 3 | Weighted terrain, GUI, testing, and benchmarking |

These are responsibility assignments, not claims that those components are complete. See `PROJECT_HANDOFF.md` for the planning context and `MEMBER2_HANDOVER.md` for Member 2's code and outstanding integration work.

## Status and next steps

Member 2's MinHeap, PriorityQueue, Dijkstra module, and six Dijkstra tests are present. This repository snapshot does not contain BFS, a shared grid implementation, weighted-terrain/GUI modules, or full application entry point, so the visualizer is not yet an end-to-end application.

Pending work includes confirming the shared grid and return contracts, integrating with BFS and the GUI/terrain modules, expanding invalid-input and edge-case coverage, and running end-to-end checks after integration. See `MEMBER2_HANDOVER.md` for details.

## Git workflow

Work on the feature branch assigned to the contributor and open a pull request into `main` for integration. Keep changes focused and do not push unfinished work directly to `main`.
