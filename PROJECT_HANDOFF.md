# Project Handoff for Codex

## Project identity

- Project: Shortest Path Visualizer
- Repository: https://github.com/aperfectrio/shortest-path-visualizer
- Owner / student: **AHAMMED TANIM** (GitHub: `aperfectrio`)
- Course: Algorithms & Lab
- Language: Python
- Team size: 3
- Current working branch for AHAMMED TANIM: `feature/dijkstra-minheap`
- Default integration branch: `main`

Use the name **AHAMMED TANIM** in project documents when a student name is needed. Do not substitute another name.

## Project goal and scope

Build a visualizer for shortest-path algorithms on a 2D grid.

The agreed primary algorithms are:
1. **BFS** for equal-cost/unweighted movement.
2. **Dijkstra** for positive weighted terrain costs.

The team explicitly decided not to make A* a primary algorithm. Do not add A* unless the team later explicitly changes the scope and the instructor's requirements allow it.

The project should help demonstrate how the algorithms explore a grid and how weighted terrain can make the cheapest path differ from the path with the fewest steps.

## Team responsibilities

| Member | Responsibility | Main tasks |
|---|---|---|
| Member 1 | Grid representation and BFS (~33%) | Grid model, BFS, queue, neighbor detection, walls/boundaries, visited tracking, BFS path reconstruction |
| **AHAMMED TANIM (Member 2)** | **Dijkstra and Min-Heap / Priority Queue (~37%)** | Dijkstra, Min-Heap implemented from scratch, Priority Queue, relaxation, distance and predecessor tracking, path reconstruction, Dijkstra tests |
| Member 3 | Weighted terrain, GUI, testing and benchmarking (~30%) | Terrain costs, grid visualization, explored-cell/path display, automated and edge-case tests, BFS-vs-Dijkstra comparison |

The percentages are rough planning estimates, not measured effort. Everyone shares integration, debugging, code review, complete-system testing, documentation, and presentation.

## Current status

- The public GitHub repository exists.
- The default branch is `main`.
- The working branch `feature/dijkstra-minheap` exists.
- The README contains the project scope, team split, a proposed integration contract, and development notes.
- At the time this handoff was prepared, the feature branch had no `PROJECT_HANDOFF.md` or `AGENTS.md`; these files are being added for Codex context.
- Do not assume algorithm source files already exist. Inspect the current branch and working tree before creating files.
- Do not claim implementation or tests are complete unless you have run them and verified the results.

## Proposed shared interface — not yet confirmed by all teammates

Suggested function signatures:

```python
bfs(grid, start, goal)
dijkstra(grid, start, goal)
```

Suggested input convention:
- `grid`: rectangular 2D list.
- `start` and `goal`: `(row, column)` coordinate tuples.
- Positive numeric cell value: traversable; value is the cost to ENTER that cell.
- `"#"`: wall / blocked cell.
- Do not charge the starting cell's cost.
- Each move adds the destination cell's entry cost.
- Movement is orthogonal only: up, down, left, right.

Suggested common return value:

```python
{
    "path": [(row, col), ...],  # [] if no route exists
    "visited": [(row, col), ...],
    "cost": 7                   # None if unreachable
}
```

**Important:** This is a proposal from project planning, not a confirmed team-wide contract. Before coding against it, coordinate with Member 1 (grid/BFS) and Member 3 (terrain/GUI/testing). Check whether the assignment brief imposes a different representation, interface, or output format.

## AHAMMED TANIM's implementation roadmap

Work in small, testable steps. Explain each step before writing substantial code.

### 1. Understand Dijkstra

Use a small weighted grid and trace:
- Initialize every distance to infinity; set the start distance to zero.
- Repeatedly select the unsettled cell with the smallest tentative distance.
- Examine its valid, unblocked neighbors.
- Relax an edge: if `dist[u] + cost_to_enter(v) < dist[v]`, update `dist[v]` and record `u) as the predecessor of `v`.
- Stop when the goal is settled, provided the priority queue is implemented correctly.
- Reconstruct the path by following predecessor links backward from the goal.

### 2. Implement Min-Heap from scratch

For a zero-indexed array representation:
- Parent: `(i - 1) // 2`
- Left child: `2 * i + 1`
- Right child: `2 * i + 2`

Implement and test:
- insert / `push` with sift-up
- extract-min / `pop` with sift-down
- empty-heap behavior
- one-element heap
- duplicate and equal priorities

Do not use Python's `heapq` as the implementation of the required heap unless the assignment/instructor explicitly permits it. The point of this role is to implement the Min-Heap yourself.

### 3. Priority Queue

Build a small Priority Queue wrapper over the Min-Heap if the team API benefits from it. Agree method names with the team. A possible interface is:
- `push(priority, item)`
- `pop_min()`
- `is_empty()`

### 4. Implement Dijkstra

Use the agreed grid and neighbor conventions. Maintain:
- tentative distance for each cell
- predecessor/parent for path reconstruction
- settled/visited cells
- a Min-Heap-backed priority queue

If using duplicate heap entries instead of decrease-key, handle stale entries safely by ignoring an entry whose priority no longer matches the current best distance.

### 5. Test cases

At minimum, test:
- 1x1 grid where start equals goal
- a simple direct route
- a weighted grid where a longer route is cheaper than a short expensive route
- walls and detours
- unreachable goal
- multiple equal-cost routes
- invalid coordinates and start/goal on a wall (agree expected behavior with the team)
- reported path cost equals the sum of entered-cell costs, excluding the start cell

### 6. Integrate

- Confirm the grid contract with Member 1.
- Confirm terrain costs and visualization/result requirements with Member 3.
- Keep work on `feature/dijkstra-minheap`.
- Commit small, meaningful changes.
- Open a pull request into `main`; do not push unfinished work directly to `main`.

## Learning and collaboration preferences

AHAMMED TANIM is familiar with DSA concepts from C++ but is currently learning Python for this Algorithms course. Teach with:
- beginner-friendly, step-by-step explanations
- logic and pseudocode before implementation
- small traced examples (especially heap array states and Dijkstra distance updates)
- simple Python syntax and clear variable names
- tests after each milestone
- no unexplained large code dumps

The user wants to use Codex as the primary coding workspace and ChatGPT as a teaching/planning partner. Codex should inspect repository state before acting, explain proposed changes, avoid overwriting teammates' work, and keep the user able to explain the implementation to the instructor.

## Open questions to resolve before integration

1. What exact grid representation and neighbor function will Member 1 provide?
2. What terrain-cost convention and result format does Member 3 need?
3. Does the assignment prohibit built-in data structures or libraries for core algorithms? In particular, is a custom Min-Heap mandatory?
4. What exact edge-case behavior should be used for invalid coordinates and blocked start/goal cells?
5. Does the instructor specify a required GUI, report, or performance metric?

Do not invent answers to these questions. Check the assignment brief or ask the team.
