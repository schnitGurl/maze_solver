from geometry import Point, Line

class Cell:
    """
    Represents a single cell in the maze grid.

    Attributes:
    - has_left_wall, has_right_wall, has_top_wall, has_bottom_wall: Booleans indicating wall presence
    - __x1, __x2, __y1, __y2: Pixel coordinates for drawing (initialized to -1)
    - __win: Reference to the Window object for drawing
    - __visited: Boolean flag indicating whether the cell has been visited during maze generation
    """

    def __init__(self, win=None):
        """
        Initializes a cell with all walls intact and default coordinates.

        Args:
        - win: Reference to the Window object for drawing
        """
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True

        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1

        self.__win = win
        self.__visited = False

    def draw(self, x1: int, y1: int, x2: int, y2: int, highlight_color=None):
        """
        Updates the cell's coordinates and draws its walls on the canvas.

        Parameters:
        - x1, y1: Top-left corner of the cell
        - x2, y2: Bottom-right corner of the cell
        """
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

        bg_color = "#d9d9d9"  # Light gray background

        #Draw walls or backgroud lines

        self.__win.draw_line(Line(Point(x1, y1), Point(x1, y2)),
                            "black" if self.has_left_wall else bg_color)
        self.__win.draw_line(Line(Point(x1, y1), Point(x2, y1)),
                            "black" if self.has_top_wall else bg_color)
        self.__win.draw_line(Line(Point(x2, y1), Point(x2, y2)),
                            "black" if self.has_right_wall else bg_color)
        self.__win.draw_line(Line(Point(x1, y2), Point(x2, y2)),
                            "black" if self.has_bottom_wall else bg_color)
    def x1(self): return self.__x1
    def y1(self): return self.__y1
    def x2(self): return self.__x2
    def y2(self): return self.__y2

    def set_position(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

#        if self.__win is None or not self.__win.is_running():
#           return # Stop drawing if window is closed

#        if highlight_color:
#            margin = 2 # Small inset so walls are still visible
#            self.__win.draw_rectangle(x1 + margin, y1 + margin, x2 - margin, y2 - margin, highlight_color)

#        if self.has_left_wall:
#            self.__win.draw_line(Line(Point(x1, y1), Point(x1, y2)), "black")
#        if self.has_top_wall:
#            self.__win.draw_line(Line(Point(x1, y1), Point(x2, y1)), "black")
#        if self.has_right_wall:
#            self.__win.draw_line(Line(Point(x2, y1), Point(x2, y2)), "black")
#        if self.has_bottom_wall:
#           self.__win.draw_line(Line(Point(x1, y2), Point(x2, y2)), "black")

    def draw_move(self, to_cell, undo=False):
        """
        Draws a line from the center of this cell to the center of another cell.

        Parameters:
        - to_cell: The Cell object to connect to
        - undo: If True, draw the line in gray (backtrack); otherwise, draw in red (forward move)
        """
        x1 = (self.__x1 + self.__x2) // 2
        y1 = (self.__y1 + self.__y2) // 2
        x2 = (to_cell.__x1 + to_cell.__x2) // 2
        y2 = (to_cell.__y1 + to_cell.__y2) // 2

        color = "gray" if undo else "red"
        self.__win.draw_line(Line(Point(x1, y1), Point(x2, y2)), color)

    def set_visited(self, visited: bool):
        """
        Sets the visited status of the cell.

        Args:
        - visited (bool): True if the cell has been visited
        """
        self.__visited = visited

    def visited(self) -> bool:
        """
        Returns whether the cell has been visited.

        Returns:
        - bool: True if visited, False otherwise
        """
        return self.__visited

    def remove_left_wall(self):
        """Removes the left wall of the cell."""
        self.has_left_wall = False

    def remove_right_wall(self):
        """Removes the right wall of the cell."""
        self.has_right_wall = False

    def remove_top_wall(self):
        """Removes the top wall of the cell."""
        self.has_top_wall = False

    def remove_bottom_wall(self):
        """Removes the bottom wall of the cell."""
        self.has_bottom_wall = False