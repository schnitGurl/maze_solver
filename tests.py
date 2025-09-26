#tests.py

import unittest
from maze2d import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells_default(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_cols)
        self.assertEqual(len(m1._Maze__cells[0]), num_rows)

    def test_maze_create_cells_square(self):
        num_cols = 5
        num_rows = 5
        m2 = Maze(0, 0, num_rows, num_cols, 20, 20)
        self.assertEqual(len(m2._Maze__cells), num_cols)
        self.assertEqual(len(m2._Maze__cells[0]), num_rows)

    def test_maze_create_cells_wide(self):
        num_cols = 20
        num_rows = 5
        m3 = Maze(0, 0, num_rows, num_cols, 15, 15)
        self.assertEqual(len(m3._Maze__cells), num_cols)
        self.assertEqual(len(m3._Maze__cells[0]), num_rows)

    def test_maze_create_cells_tall(self):
        num_cols = 4
        num_rows = 25
        m4 = Maze(0, 0, num_rows, num_cols, 8, 8)
        self.assertEqual(len(m4._Maze__cells), num_cols)
        self.assertEqual(len(m4._Maze__cells[0]), num_rows)

    def test_maze_create_cells_minimal(self):
        num_cols = 1
        num_rows = 1
        m5 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m5._Maze__cells), 1)
        self.assertEqual(len(m5._Maze__cells[0]), 1)

    def test_break_entrance_and_exit(self):
        m = Maze(0, 0, 5, 5, 10, 10)
        m._Maze__break_entrance_and_exit()

        entrance = m._Maze__cells[0][0]
        exit_cell = m._Maze__cells[4][4]

        self.assertFalse(entrance.has_top_wall)
        self.assertFalse(exit_cell.has_bottom_wall)

    def test_seeded_maze_consistency(self):
        m1 = Maze(0, 0, 5, 5, 10, 10, seed=42)
        m1._Maze__break_entrance_and_exit()
        m1._Maze__visit_cell(0, 0)

        m2 = Maze(0, 0, 5, 5, 10, 10, seed=42)
        m2._Maze__break_entrance_and_exit()
        m2._Maze__visit_cell(0, 0)

        # Compare visited flags for consistency
        for col in range(5):
            for row in range(5):
                self.assertEqual(
                    m1._Maze__cells[col][row].visited(),
                    m2._Maze__cells[col][row].visited()
                )

    def test_reset_cells_visited(self):
        m = Maze(0, 0, 3, 3, 10, 10)
        m._Maze__visit_cell(0, 0)

        # Confirm some cells are visited
        visited_before = any(cell.visited() for col in m._Maze__cells for cell in col)
        self.assertTrue(visited_before)

        m._Maze__reset_cells_visited()

        # Confirm all cells are now unvisited
        for col in m._Maze__cells:
            for cell in col:
                self.assertFalse(cell.visited())

    def test_maze_solver_returns_true(self):
        m = Maze(0, 0, 5, 5, 10, 10, seed=123)
        m._Maze__visit_cell(0, 0)
        m._Maze__reset_cells_visited()
        result = m.solve()
        self.assertTrue(result)

if __name__ == "__main__":
    unittest.main()