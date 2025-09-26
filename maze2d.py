# maze2d.py

import random
from maze import Cell
from geometry import Line, Point

class Maze:
    """
    Represents a 2D maze composed of Cell objects arranged in a column-major grid.
    Each column contains a list of cells ordered by row.

    Attributes:
        __x1 (int): Starting x-coordinate of the maze.
        __y1 (int): Starting y-coordinate of the maze.
        __rows (int): Number of rows in the maze.
        __cols (int): Number of columns in the maze.
        __cell_size_x (int): Width of each cell.
        __cell_size_y (int): Height of each cell.
        __win (Window): The window object used for drawing.
        __cells (list): 2D list of Cell objects, indexed as [col][row].
    """

    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win=None, seed=None):
        """
        Initializes the Maze object and creates the grid of cells.

        Args:
            x1 (int): Starting x-coordinate of the maze.
            y1 (int): Starting y-coordinate of the maze.
            num_rows (int): Number of rows in the maze.
            num_cols (int): Number of columns in the maze.
            cell_size_x (int): Width of each cell.
            cell_size_y (int): Height of each cell.
            win (Window): The window object used for drawing.
        """
        self.__x1 = x1
        self.__y1 = y1
        self.__rows = num_rows
        self.__cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win

        if seed is not None:
            random.seed(seed)

        self.__create_cells()

    def __create_cells(self):
        """
        Creates a 2D grid of Cell objects in column-major order.
        Each cell is drawn immediately after creation using __draw_cell().
        """
        self.__cells = []

        for col in range(self.__cols):
            column_cells = []
            for row in range(self.__rows):
                cell = Cell(self.__win)
                column_cells.append(cell)
            self.__cells.append(column_cells)

        for col in range(self.__cols):
            for row in range(self.__rows):
                self.__draw_cell(col, row)

    def __draw_cell(self, i, j, highlight_color=None):
        """
        Draws the cell at column i and row j using its calculated position,
        then animates the drawing.

        Args:
            i (int): Column index of the cell.
            j (int): Row index of the cell.
        """
        if self.__win is None:
            return

        x1 = self.__x1 + i * self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y

        cell = self.__cells[i][j]
        cell.set_position(x1, y1, x2, y2)  # 👈 Add this line

        cell.draw(x1, y1, x2, y2, highlight_color)
        self.__animate()

    def get_cell(self, col, row):
        """
        Returns the cell at the specified column and row.

        Args:
            col (int): Column index.
            row (int): Row index.

        Returns:
            Cell: The cell at the given position.
        """
        return self.__cells[col][row]

    def __animate(self):
        """
        Animates the drawing of a cell by refreshing the window and pausing briefly.
        This allows the user to visually follow the maze being built or solved.

        Behavior:
            - Calls the window's redraw() method to update the display.
            - Pauses for 0.05 seconds to make the animation visible.
        """
        if self.__win is None or not self.__win.is_running():
            return
        
        try:
            self.__win.redraw()
            self.__win.update()  # Forces GUI update
            self.__win.pause(self.__win.get_speed())
        except:
            pass  # Silently ignore if window is closed

    def generate_maze(self):
        """
        Public method to generate the maze using recursive backtracking.
        Starts from the top-left cell and carves paths through the grid.
        """
        entrance = self.__cells[0][0]
        entrance.remove_top_wall()  # Create entrance
        self.__draw_cell(0, 0, highlight_color="green")      # Redraw entrance cell
        
        #Remove exit wall early
        exit_cell = self.__cells[self.__cols - 1][self.__rows - 1]
        exit_cell.remove_bottom_wall()

        self.__visit_cell(0, 0)

        self.__reset_cells_visited()

        # Delay only the drawing of the exit cell

        def _finalize_exit():
            self.__draw_cell(self.__cols - 1, self.__rows - 1, highlight_color="maroon")
             # Redraw all cells to reflect final wall states
            for col in range(self.__cols):
                for row in range(self.__rows):
                    if (col, row) == (0, 0):
                        self.__draw_cell(col, row, highlight_color="green")
                    elif (col, row) == (self.__cols - 1, self.__rows - 1):
                        self.__draw_cell(col, row, highlight_color="maroon")
                    else:
                        self.__draw_cell(col, row)

        if self.__win is not None:
            self.__win.get_root().after(10, _finalize_exit)

    def __visit_cell(self, col, row):
        """
        Recursively visits cells to carve out a maze path.

        Args:
            col (int): Column index of the current cell.
            row (int): Row index of the current cell.
        """
        if self.__win is not None and not self.__win.is_running():
            return

        current = self.__cells[col][row]
        current.set_visited(True)

        # Always redraw the current cell to reflect visited status
        self.__draw_cell(col, row)

        neighbors = self.__get_unvisited_neighbors(col, row)
        random.shuffle(neighbors)

        for direction, n_col, n_row in neighbors:
            neighbor = self.__cells[n_col][n_row]
            if not neighbor.visited():
                self.__remove_walls(current, neighbor, direction)
                self.__draw_cell(col, row)
                self.__draw_cell(n_col, n_row)
                self.__visit_cell(n_col, n_row)

    def __get_unvisited_neighbors(self, col, row):
        """
        Returns a list of unvisited neighboring cells with direction labels.

        Args:
            col (int): Column index of the current cell.
            row (int): Row index of the current cell.

        Returns:
            list: Tuples of (direction, neighbor_col, neighbor_row)
        """
        neighbors = []

        if col > 0 and not self.__cells[col - 1][row].visited():
            neighbors.append(("left", col - 1, row))
        if col < self.__cols - 1 and not self.__cells[col + 1][row].visited():
            neighbors.append(("right", col + 1, row))
        if row > 0 and not self.__cells[col][row - 1].visited():
            neighbors.append(("top", col, row - 1))
        if row < self.__rows - 1 and not self.__cells[col][row + 1].visited():
            neighbors.append(("bottom", col, row + 1))

        return neighbors

    def __remove_walls(self, current, neighbor, direction):
        """
        Removes walls between two adjacent cells based on direction.

        Args:
            current (Cell): The current cell.
            neighbor (Cell): The neighboring cell.
            direction (str): Direction from current to neighbor.
        """
        if direction == "left":
            current.remove_left_wall()
            neighbor.remove_right_wall()
        elif direction == "right":
            current.remove_right_wall()
            neighbor.remove_left_wall()
        elif direction == "top":
            current.remove_top_wall()
            neighbor.remove_bottom_wall()
        elif direction == "bottom":
            current.remove_bottom_wall()
            neighbor.remove_top_wall()

    def __break_entrance_and_exit(self):
        """
        Removes the top wall of the top-left cell (entrance)
        and the bottom wall of the bottom-right cell (exit),
        then redraws both cells.
        """
        entrance = self.__cells[0][0]
        entrance.has_top_wall = False
        self.__draw_cell(0, 0)

        exit_cell = self.__cells[self.__cols - 1][self.__rows - 1]
        exit_cell.has_bottom_wall = False
        self.__draw_cell(self.__cols - 1, self.__rows - 1)

    def __reset_cells_visited(self):
        """
        Resets the visited flag of all cells in the maze to False.
        """
        for col in range(self.__cols):
            for row in range(self.__rows):
                self.__cells[col][row].set_visited(False)

    """Solve Method"""
    def solve(self):
        return self.__solve_r(0, 0)

    def __solve_r(self, col, row):
        self.__animate()

        current = self.__cells[col][row]
        current.set_visited(True)

        # Check if we're at the goal
        if col == self.__cols - 1 and row == self.__rows - 1:
            return True

        directions = [
            ("left", col - 1, row, not current.has_left_wall),
            ("right", col + 1, row, not current.has_right_wall),
            ("up", col, row - 1, not current.has_top_wall),
            ("down", col, row + 1, not current.has_bottom_wall),
        ]

        for direction, n_col, n_row, can_move in directions:
            if 0 <= n_col < self.__cols and 0 <= n_row < self.__rows and can_move:
                neighbor = self.__cells[n_col][n_row]
                if not neighbor.visited():
                    self.__draw_move(current, neighbor)
                    if self.__solve_r(n_col, n_row):
                        return True
                    self.__draw_move(neighbor, current)  # Undo move

        return False
    
    def solve(self):
        result = self.__solve_r(0, 0)
        print("Maze solved:", result)  # Debug output
        return result

    def __draw_move(self, from_cell, to_cell, undo=False):
        if self.__win is None or not self.__win.is_running():
            return

        x1 = (from_cell.x1() + from_cell.x2()) // 2
        y1 = (from_cell.y1() + from_cell.y2()) // 2
        x2 = (to_cell.x1() + to_cell.x2()) // 2
        y2 = (to_cell.y1() + to_cell.y2()) // 2

        color = "gray" if undo else "red"
        self.__win.draw_line(Line(Point(x1, y1), Point(x2, y2)), color)