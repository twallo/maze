import time
import random
from graphics import Window
from cell import Cell

class Maze:
    def __init__(
        self,
        x1: int,
        y1: int,
        num_rows: int,
        num_cols: int,
        cell_size_x: int,
        cell_size_y: int,
        win: Window=None, # Optional
        seed=None,
    ):

        # Input validation
        if num_rows <= 0 or num_cols <= 0:
            raise ValueError("Maze must have positive number of rows and columns")
        if cell_size_x <= 0 or cell_size_y <= 0:
            raise ValueError("Cell size must be positive")


        # Store inputs
        self._x1 = x1
        self._y1 = y1
        self._rows = num_rows
        self._cols = num_cols
        self._cell_w = cell_size_x
        self._cell_h = cell_size_y
        self._win = win

        # 2D grid of cells (column-major): __cells[i][j]
        self.__cells = []  # list of columns; each column is a list of rows

        # Seed randomness if provided
        if seed is not None:
            random.seed(seed)

        # Build the grid
        self.__create_cells()

        # start carving from top-left
        self.__break_walls_r(0, 0)

        # Create entrance and exit
        self.__break_entrance_and_exit()

        # reset visited flags for reuse
        self.__reset_cells_visited()

    def __create_cells(self) -> None:
        for i in range(self._cols):
            column = []
            for j in range(self._rows):
                column.append(Cell(self._win))
            self.__cells.append(column)

        for i in range(self._cols):
            for j in range(self._rows):
                self.__draw_cell(i, j)
        
    def __draw_cell(self, i: int, j: int) -> None:
        cell = self.__cells[i][j]

        x1 = self._x1 + i * self._cell_w
        y1 = self._y1 + j * self._cell_h
        x2 = x1 + self._cell_w
        y2 = y1 + self._cell_h

        cell.draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self, delay: float = 0.05) -> None:
        if self._win: # only animate if window exists
            self._win.redraw()
            time.sleep(delay)

    def __break_entrance_and_exit(self):
        """Remove entrance (top-left) and exit (bottom-right) walls."""
        # Entrance
        entrance = self.__cells[0][0]
        entrance.has_top_wall = False
        self.__draw_cell(0, 0)

        # Exit
        exit_cell = self.__cells[self._cols - 1][self._rows - 1]
        exit_cell.has_bottom_wall = False
        self.__draw_cell(self._cols - 1, self._rows - 1)

    def __break_walls_r(self, i, j):
        """Recursively carve paths in the maze using depth-first traversal."""
        cell = self.__cells[i][j]
        cell.visited = True

        # Randomize the order of directions
        directions = ["up", "down", "left", "right"]
        random.shuffle(directions)

        for direction in directions:
            ni, nj = i, j  # neighbor indices

            if direction == "up":
                nj -= 1
            elif direction == "down":
                nj += 1
            elif direction == "left":
                ni -= 1
            elif direction == "right":
                ni += 1

            # Check bounds
            if ni < 0 or ni >= self._cols or nj < 0 or nj >= self._rows:
                continue

            neighbor = self.__cells[ni][nj]

            # Only visit unvisited neighbors
            if neighbor.visited:
                continue

            # Break walls between current cell and neighbor
            if direction == "up":
                cell.has_top_wall = False
                neighbor.has_bottom_wall = False
            elif direction == "down":
                cell.has_bottom_wall = False
                neighbor.has_top_wall = False
            elif direction == "left":
                cell.has_left_wall = False
                neighbor.has_right_wall = False
            elif direction == "right":
                cell.has_right_wall = False
                neighbor.has_left_wall = False

            # Redraw the affected cells to update the display
            if self._win:
                self.__draw_cell(i, j)
                self.__draw_cell(ni, nj)

            # Recursively visit the neighbor
            self.__break_walls_r(ni, nj)

    def __reset_cells_visited(self):
        """Reset all cells' visited property to False."""
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    def solve(self):
        return self._solve_r(0, 0)

    def _solve_r(self, i: int, j: int):
        self.__animate()
        cell = self.__cells[i][j]
        cell.visited = True
        if i == self._cols - 1 and j == self._rows - 1:
            return True

        for direction in ["up", "down", "left", "right"]:
            ni, nj = i, j  # neighbor indices

            if direction == "up":
                nj -= 1
            elif direction == "down":
                nj += 1
            elif direction == "left":
                ni -= 1
            elif direction == "right":
                ni += 1

            # Check bounds
            if ni < 0 or ni >= self._cols or nj < 0 or nj >= self._rows:
                continue
            
            neighbor = self.__cells[ni][nj]

            # Only visit unvisited neighbors
            if neighbor.visited:
                continue

            # Check if a valid move
            if direction == "up" and cell.has_top_wall:
                continue
            if direction == "down" and cell.has_bottom_wall:
                continue
            if direction == "left" and cell.has_left_wall:
                continue
            if direction == "right" and cell.has_right_wall:
                continue

            # Draw a line to next potential cell in the solution
            if self._win:
                cell.draw_move(neighbor)

            # Recursively visit the neighbor
            if self._solve_r(ni, nj):
                return True

            # No solution, rewind the line
            if self._win:
                cell.draw_move(neighbor, True)

        return False
            
