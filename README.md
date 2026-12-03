# Shortest Path Visualizer

A team project that models a 2D grid as a graph and visualizes shortest-path algorithms.

## Algorithms in scope

- **BFS** for grids where every move has equal cost.
- **Dijkstra** for grids with positive weighted terrain costs.
- **A*** is intentionally not part of the primary implementation. Do not add it unless the team explicitly decides to do so.

## Team and responsibilities

Three-member team:

| Member | Main responsibility | Supporting work |
|---|---|---|
| Member 1 | Grid representation and BFS | Queue implementation, neighbor detection, walls/boundaries, visited tracking, BFS path reconstruction |
| Member 2 (aperfectrio) | Dijkstra and priority queue | Min-Heap from scratch, Priority Queue, relaxation, distance/predecessor tracking, Dijkstra path reconstruction |
| Member 3 | Weighted terrain, GUI, testing and benchmarking | Terrain cost model, visualization of visited cells/path, automated tests, runtime/explored-cell comparison |

Estimated workload discussed: Member 1 ~33%, Member 2 ~37%, Member 3 ~30%. These are planning estimates, not measured effort. All members share integration, debugging, code review, edge-case testing, documentation and presentation.

## Shared integration contract (proposed; confirm with all members)

Both algorithms should expose the same call shape:

```python
bfs(grid, start, goal)
dijkstra(grid, start, goal)
```

Inputs:
- `grid`: rectangular 2D list.
- `start`, `goal`: `(row, column)` tuples.
- A positive numeric cell value means traversable and is the cost to ENTER that cell.
- `"#"` means a wall.
- The starting cell's cost is not charged; each move adds the destination cell's cost.
- Orthogonal neighbors only (up, down, left, right), unless the team explicitly agrees otherwise.

Return dictionary:
- `path`: ordered list of coordinate tuples from start to goal; `[]` if unreachable.
- `visited`: coordinates explored/settled by the algorithm, suitable for visualization.
- `cost`: total path cost; `None` if unreachable.

This convention was proposed in the ChatGPT planning discussion, not yet confirmed by every teammate. Coordinate with Member 1 and Member 3 before relying on it.

## Git workflow

- `main` is the shared integration branch.
- Each member works on a feature branch.
- Member 2 branch: `feature/dijkstra-minheap`.
- Commit small, meaningful changes and open pull requests into `main`.
- Do not push unfinished work directly to `main`.
- Agree on interfaces before algorithm/UI integration.

## Suggested project layout

```text
algorithms/
  bfs.py
  dijkstra.py
data_structures/
  queue.py
  min_heap.py
grid/
visualization/
tests/
main.py
README.md
```

The repository may evolve; do not create duplicate modules if teammates have already added equivalents.

## Development priorities

1. Agree on grid representation, movement rules, and return format.
2. Implement and test the core algorithms and required data structures from scratch if the assignment requires it.
3. Connect algorithms to the common grid model.
4. Build visualization.
5. Test edge cases and benchmark.
6. Prepare documentation and presentation.

## Important constraints

- Avoid unnecessary scope such as A* for the primary version.
- Confirm from the assignment brief whether built-in containers/libraries are restricted. In particular, do not assume `heapq` is allowed for the required Min-Heap/Priority Queue implementation.
- Keep the implementation simple enough that all team members can explain it in the presentation.
