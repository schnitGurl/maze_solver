from window import Window
from maze2d import Maze

def main():
    win = Window(600, 600)
    win.set_speed(0.1)

    maze = Maze(50, 50, 5, 5, 100, 100, win)

    def run_maze():
        maze.generate_maze()
        maze.solve()

    win.get_root().after(100, run_maze)
    win.wait_for_close()

if __name__ == "__main__":
    main()