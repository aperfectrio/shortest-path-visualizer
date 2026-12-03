"""Unit tests for the weighted-grid Dijkstra implementation."""

import unittest

from algorithms.dijkstra import dijkstra


class TestDijkstra(unittest.TestCase):
    def test_finds_a_normal_shortest_path(self):
        grid = [
            [1, 1, 1],
            [1, 1, 1],
        ]

        result = dijkstra(grid, (0, 0), (0, 2))

        self.assertEqual(result["path"], [(0, 0), (0, 1), (0, 2)])
        self.assertEqual(result["cost"], 2)
        self.assertIn((0, 2), result["visited"])

    def test_chooses_a_cheaper_weighted_detour(self):
        grid = [
            [1, 9, 1],
            [1, 1, 1],
        ]

        result = dijkstra(grid, (0, 0), (0, 2))

        self.assertEqual(result["path"], [
            (0, 0), (1, 0), (1, 1), (1, 2), (0, 2)
        ])
        self.assertEqual(result["cost"], 4)

    def test_returns_empty_path_when_goal_is_unreachable(self):
        grid = [
            [1, "#", 1],
            [1, "#", 1],
            [1, "#", 1],
        ]

        result = dijkstra(grid, (0, 0), (0, 2))

        self.assertEqual(result["path"], [])
        self.assertIsNone(result["cost"])

    def test_start_equal_to_goal_has_zero_cost(self):
        grid = [[3, 1], [1, 1]]
        start = (0, 0)

        result = dijkstra(grid, start, start)

        self.assertEqual(result["path"], [start])
        self.assertEqual(result["cost"], 0)
        self.assertEqual(result["visited"], [start])

    def test_path_does_not_pass_through_walls(self):
        grid = [
            [1, "#", 1],
            [1, 1, 1],
            [1, "#", 1],
        ]

        result = dijkstra(grid, (0, 0), (0, 2))

        self.assertTrue(result["path"])
        for row, column in result["path"]:
            self.assertNotEqual(grid[row][column], "#")
        self.assertEqual(result["cost"], 4)

    def test_single_row_grid(self):
        grid = [[2, 3, 1, 4]]

        result = dijkstra(grid, (0, 0), (0, 3))

        self.assertEqual(result["path"], [(0, 0), (0, 1), (0, 2), (0, 3)])
        self.assertEqual(result["cost"], 8)


if __name__ == "__main__":
    unittest.main()
