# AGENTS.md — Working rules for this repository

## Before making changes
- Inspect the current branch, file tree, and existing code before creating or editing files.
- The project owner/student is **AHAMMED TANIM**. Use this exact name when needed.
- Preserve teammates' work. Do not overwrite or duplicate existing modules.
- The active Member 2 branch is `feature/dijkstra-minheap`; integrate through pull requests to `main`.

## Project scope
- Primary algorithms: BFS and Dijkstra.
- A* is intentionally out of the primary scope. Do not add it unless the team explicitly approves the change.
- Keep the implementation appropriate for an Algorithms course and easy for the team to explain.

## Member 2 ownership
AHAMMED TANIM owns:
- Dijkstra's algorithm
- Min-Heap implemented from scratch
- Priority Queue based on that heap
- relaxation and distance updates
- predecessor tracking and Dijkstra path reconstruction
- tests for the Dijkstra/heap modules

Do not silently take ownership of Member 1's BFS/grid module or Member 3's GUI/terrain module. Coordinate interfaces with them.

## Correctness and implementation
- Follow the instructor's assignment brief and lecture conventions over assumptions in planning notes.
- The shared grid API in README.md and PROJECT_HANDOFF.md is only proposed until all teammates confirm it.
- Do not use `heapq` to replace the custom heap if the assignment requires a from-scratch Min-Heap.
- If using duplicate priority-queue entries, discard stale entries before processing a node.
- Add tests for empty/single-element heaps, duplicate priorities, blocked cells, unreachable goals, equal-cost paths, and path-cost calculation.
- Run relevant tests after changes and report exactly what passed or failed. Never claim tests were run if they were not.

## Collaboration style
- Explain the algorithm and intended file changes before making broad changes.
- Prefer small, focused commits and readable Python.
- Use beginner-friendly explanations and comments where they clarify non-obvious logic.
- Avoid unnecessary dependencies and avoid adding A* or unrelated features.
- Keep README and documentation aligned with the implementation; clearly mark unconfirmed interface decisions.
