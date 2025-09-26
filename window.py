from tkinter import Tk, Canvas
import time

class Window:
    """
    A simple wrapper around Tkinter's window and canvas system.

    Public Methods:
    - wait_for_close(): Starts the window loop and keeps it open until closed.
    - close(): Gracefully shuts down the window when the user clicks the close button.
    - draw_line(line, fill_color): Draws a Line object on the canvas with the specified color.
    - redraw(): Refreshes the window visuals manually.
    - pause(seconds): Pauses execution for a short time (used for animation).
    - get_root(): Returns the internal Tkinter root window for scheduling tasks.

    Private Attributes:
    - __root: The main Tkinter root window.
    - __canvas: The drawing canvas inside the window.
    - __running: A flag indicating whether the window loop is active.

    Private Methods:
    - __redraw(): Internal method to refresh the window visuals.
    """

    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("My Window")
        self.__canvas = Canvas(self.__root, width=width, height=height)
        self.__canvas.pack()
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)  # Hook close button to custom shutdown
        self.__speed = 0.05  # Default animation delay in seconds

    def set_speed(self, seconds):
        """
        Sets the animation speed (delay between steps).

        Parameters:
        - seconds (float): Delay in seconds.
        """
        self.__speed = seconds

    def get_speed(self):
        """
        Returns the current animation speed.

        Returns:
        - float: Delay in seconds.
        """
        return self.__speed

    def __redraw(self):
        """
        Internal method to refresh the window visuals.
        """
        self.__root.update_idletasks()
        self.__root.update()

    def redraw(self):
        """
        Public method to refresh the window visuals manually.
        Useful for animations or incremental drawing.
        """
        self.__redraw()

    def update(self):
        """
        Forces an immediate update of the window.
        Useful for animations or when manual refresh is needed.
        """
        self.__root.update_idletasks()
        self.__root.update()

    def pause(self, seconds):
        """
        Pauses execution for a short time.

        Parameters:
        - seconds (float): Duration to pause, in seconds.
        """
        time.sleep(seconds)

    def is_running(self):
        """
        Returns whether the window is still active.

        Returns:
        - bool: True if the window is running, False if closed.
        """
        return self.__running

    def wait_for_close(self):
        """
        Starts the window loop and keeps it open until closed by the user.
        """
        self.__running = True
        while self.__running:
            self.__redraw()

    def close(self):
        """
        Gracefully shuts down the window when the user clicks the close button.
        """
        self.__running = False
        self.__root.destroy()

    def draw_line(self, line, fill_color="black"):
        """
        Draws a Line object on the canvas using the specified fill color.

        Parameters:
        - line: An instance of the Line class.
        - fill_color: A string representing the color to use for the line.
        """
        line.draw(self.__canvas, fill_color)

    def draw_rectangle(self, x1, y1, x2, y2, fill_color):
        self.__canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline="")

    def get_root(self):
        """
        Returns the internal Tkinter root window.
        Useful for scheduling tasks after the window opens.
        """
        return self.__root