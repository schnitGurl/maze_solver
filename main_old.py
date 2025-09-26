from window import Window
from maze import Cell

def main():
    win = Window(600, 600)

    # Cell 1: All walls
    cell1 = Cell(win)
    cell1.draw(50, 50, 150, 150)

    # Cell 2: No top wall
    cell2 = Cell(win)
    cell2.has_top_wall = False
    cell2.draw(200, 50, 300, 150)

    # Cell 3: No left or bottom wall
    cell3 = Cell(win)
    cell3.has_left_wall = False
    cell3.has_bottom_wall = False
    cell3.draw(350, 50, 450, 150)

    # Cell 4: Only right wall
    cell4 = Cell(win)
    cell4.has_left_wall = False
    cell4.has_top_wall = False
    cell4.has_bottom_wall = False
    cell4.draw(50, 200, 150, 300)

    # Cell 5: No walls at all
    cell5 = Cell(win)
    cell5.has_left_wall = False
    cell5.has_right_wall = False
    cell5.has_top_wall = False
    cell5.has_bottom_wall = False
    cell5.draw(200, 200, 300, 300)

    # 🔴 Draw moves between cells
    cell1.draw_move(cell2)              # Red line: forward move
    cell2.draw_move(cell3)              # Red line: forward move
    cell3.draw_move(cell2, undo=True)   # Gray line: backtrack
    cell2.draw_move(cell5)              # Red line: forward move
    cell5.draw_move(cell4, undo=True)   # Gray line: backtrack

    win.wait_for_close()

if __name__ == "__main__":
    main()