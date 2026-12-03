"""Dijkstra's shortest-path algorithm for a weighted 2D grid."""

try:
    from data_structures.priority_queue import PriorityQueue
except ModuleNotFoundError:  # Also support: python algorithms/dijkstra.py
    from ..data_structures.priority_queue import PriorityQueue


def dijkstra(grid, start, goal):
    """Find the least-cost orthogonal path through a weighted grid.

    Positive numeric cells can be entered, and their value is the entry cost.
    The string "#" represents a blocked cell. The start cell's cost is not
    charged. Return a dictionary with path, visited cells, and total cost.
    """
    if not grid or not grid[0]:
        raise ValueError("grid must be a non-empty rectangular list")

    row_count = len(grid)
    column_count = len(grid[0])
    if any(len(row) != column_count for row in grid):
        raise ValueError("grid must be rectangular")

    def is_open(cell):
        row, column = cell
        return (
            0 <= row < row_count
            and 0 <= column < column_count
            and grid[row][column] != "#"
        )

    if not is_open(start) or not is_open(goal):
        return {"path": [], "visited": [], "cost": None}

    distances = {start: 0}
    predecessors = {}
    visited = []
    queue = PriorityQueue()
    queue.push(0, start)

    while not queue.is_empty():
        current_distance, current = queue.pop_min()

        # A better route may have been queued after this entry was added.
        if current_distance != distances.get(current):
            continue

        visited.append(current)
        if current == goal:
            break

        row, column = current
        neighbors = [
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ]

        for neighbor in neighbors:
            if not is_open(neighbor):
                continue

            next_row, next_column = neighbor
            entry_cost = grid[next_row][next_column]
            if not isinstance(entry_cost, (int, float)) or entry_cost <= 0:
                raise ValueError("open grid cells must have positive numeric costs")

            new_distance = current_distance + entry_cost
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                predecessors[neighbor] = current
                queue.push(new_distance, neighbor)

    if goal not in distances:
        return {"path": [], "visited": visited, "cost": None}

    # Follow predecessor links from goal back to start, then reverse the list.
    path = []
    current = goal
    while current != start:
        path.append(current)
        current = predecessors[current]
    path.append(start)
    path.reverse()

    return {"path": path, "visited": visited, "cost": distances[goal]}


if __name__ == "__main__":
    sample_grid = [
        [1, 1, 5],
        ["#", 1, 1],
        [1, 1, 1],
    ]
    print(dijkstra(sample_grid, (0, 0), (0, 2)))
