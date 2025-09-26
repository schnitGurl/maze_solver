# geometry.py

class Point:
    """
    Represents a point in 2D space using pixel coordinates.

    Public Attributes:
    - x: The horizontal position (0 is left edge of screen)
    - y: The vertical position (0 is top edge of screen)
    """

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        # Helpful for debugging and printing
        return f"Point(x={self.x}, y={self.y})"


class Line:
    """
    Represents a line segment between two Point objects.

    Public Attributes:
    - p1: The starting Point of the line
    - p2: The ending Point of the line

    Public Methods:
    - draw(canvas, fill_color): Draws the line on a Tkinter Canvas
    """

    def __init__(self, p1: Point, p2: Point):
        self.p1 = p1
        self.p2 = p2

    def draw(self, canvas, fill_color: str = "black") -> None:
        """
        Draws the line on the given Tkinter canvas using the specified fill color.

        Parameters:
        - canvas: A Tkinter Canvas object
        - fill_color: A string like "red", "blue", "black", etc.
        """
        canvas.create_line(
            self.p1.x, self.p1.y,
            self.p2.x, self.p2.y,
            fill=fill_color,
            width=2
        )