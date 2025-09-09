import unittest
from maze import Maze


class Tests(unittest.TestCase):
    # -------------------------
    # Positive tests
    # -------------------------
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_cols)
        self.assertEqual(len(m1._Maze__cells[0]), num_rows)

    def test_maze_small(self):
        m = Maze(0, 0, 2, 2, 5, 5)
        self.assertEqual(len(m._Maze__cells), 2)
        self.assertEqual(len(m._Maze__cells[0]), 2)

    def test_maze_single_row(self):
        m = Maze(0, 0, 1, 5, 10, 10)
        self.assertEqual(len(m._Maze__cells), 5)
        self.assertEqual(len(m._Maze__cells[0]), 1)

    def test_maze_single_column(self):
        m = Maze(0, 0, 6, 1, 10, 10)
        self.assertEqual(len(m._Maze__cells), 1)
        self.assertEqual(len(m._Maze__cells[0]), 6)

    def test_maze_large(self):
        m = Maze(0, 0, 30, 20, 15, 15)
        self.assertEqual(len(m._Maze__cells), 20)
        self.assertEqual(len(m._Maze__cells[0]), 30)

    # -------------------------
    # Negative tests
    # -------------------------
    def test_maze_zero_rows(self):
        with self.assertRaises(ValueError):
            Maze(0, 0, 0, 5, 10, 10)

    def test_maze_zero_cols(self):
        with self.assertRaises(ValueError):
            Maze(0, 0, 5, 0, 10, 10)

    def test_maze_negative_rows(self):
        with self.assertRaises(ValueError):
            Maze(0, 0, -3, 5, 10, 10)

    def test_maze_negative_cols(self):
        with self.assertRaises(ValueError):
            Maze(0, 0, 5, -4, 10, 10)

    def test_maze_invalid_cell_size(self):
        with self.assertRaises(ValueError):
            Maze(0, 0, 5, 5, 0, 10)  # cell_size_x = 0
        with self.assertRaises(ValueError):
            Maze(0, 0, 5, 5, 10, -2)  # cell_size_y < 0

    def test_break_entrance_and_exit(self):
        num_cols = 5
        num_rows = 4
        m = Maze(0, 0, num_rows, num_cols, 10, 10)

        # Call the private method using name-mangling
        # m._Maze__break_entrance_and_exit()

        # Check entrance
        entrance = m._Maze__cells[0][0]
        self.assertFalse(entrance.has_top_wall)

        # Check exit
        exit_cell = m._Maze__cells[num_cols - 1][num_rows - 1]
        self.assertFalse(exit_cell.has_bottom_wall)

    def test_reset_cells_visited(self):
        num_cols = 4
        num_rows = 3
        m = Maze(0, 0, num_rows, num_cols, 10, 10, seed=42)

        # Check all cells are now unvisited
        some_visited = any(
            cell.visited for col in m._Maze__cells for cell in col
        )
        self.assertFalse(some_visited)

    def test_solve_small_maze(self):
        num_cols = 3
        num_rows = 3
        cell_size = 10

        # Create a small maze with a fixed seed for reproducibility
        m = Maze(0, 0, num_rows, num_cols, cell_size, cell_size, seed=42)

        # Solve the maze
        solved = m.solve()

        # Check that the maze is solvable
        self.assertTrue(solved)

        # Ensure all cells have been visited (or at least part of traversal occurred)
        visited_cells = [
            cell.visited for col in m._Maze__cells for cell in col
        ]
        self.assertTrue(any(visited_cells))
    
if __name__ == "__main__":
    unittest.main()

