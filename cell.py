from graphics import Window, Line, Point

class Cell:
    def __init__(self, win: Window=None):
        # Walls — every cell starts with all 4 walls intact
        self.has_left_wall   = True
        self.has_right_wall  = True
        self.has_top_wall    = True
        self.has_bottom_wall = True

        # Coordinates on the canvas (to be set later when positioned)
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1

        # Reference to the Window object
        self.__win = win

        # Track if the cell has been visited
        self.visited = False
        
    def draw(self, x1: int, y1: int, x2: int, y2: int):
        """Draw the cell on the canvas with given coordinates."""
        # Update internal coordinates
        self.__x1, self.__y1 = x1, y1
        self.__x2, self.__y2 = x2, y2

        # Skip drawing if no window
        if self.__win is None:
            return

        # Set background color for removed walls
        bg_color = "#d9d9d9"  # default Tkinter canvas background on most OSes

        # Draw each wall
        # If wall exists → draw black
        # If wall does not exist → draw bg_color (overwrite previous line)
        left = Line(Point(x1, y1), Point(x1, y2))
        self.__win.draw_line(left, "black" if self.has_left_wall else bg_color)

        top = Line(Point(x1, y1), Point(x2, y1))
        self.__win.draw_line(top, "black" if self.has_top_wall else bg_color)

        right = Line(Point(x2, y1), Point(x2, y2))
        self.__win.draw_line(right, "black" if self.has_right_wall else bg_color)

        bottom = Line(Point(x1, y2), Point(x2, y2))
        self.__win.draw_line(bottom, "black" if self.has_bottom_wall else bg_color)
            

    def draw_move(self, to_cell, undo=False):
        """Draw a path between this cell and another cell."""
        if self.__win is None:
            return  # logic only, no drawing

        # Find centers
        x_mid = (self.__x1 + self.__x2) // 2
        y_mid = (self.__y1 + self.__y2) // 2
        to_x_mid = (to_cell.__x1 + to_cell.__x2) // 2
        to_y_mid = (to_cell.__y1 + to_cell.__y2) // 2

        # Choose color
        color = "gray" if undo else "red"

        # Draw line from center of this cell to center of target cell
        self.__win.draw_line(Line(Point(x_mid, y_mid), Point(to_x_mid, to_y_mid)), color)
