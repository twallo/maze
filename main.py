from graphics import Window
from cell import Cell
from maze import Maze

# Main entry point
def main():
    # Create window
    win = Window(600, 500)

    # Create a maze
    maze = Maze(50, 50, 10, 10, 40, 40, win, 10)

    # Solve the maze
    print("maze created")
    is_solvable = maze.solve()
    if not is_solvable:
        print("maze can not be solved!")
    else:
        print("maze solved!")

    # Wait for user to close
    win.wait_for_close()


if __name__ == "__main__":
    main()

