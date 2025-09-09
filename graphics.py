from tkinter import Tk, BOTH, Canvas

class Window:
    def __init__(self, width, height):

        # Create the root widget
        self.root = Tk()
        self.root.title("Maze Solver")

        # Create the canvas
        self.canvas = Canvas(self.root, bg="white", width=width, height=height)
        self.canvas.pack(fill=BOTH, expand=True)

        # Running State
        self.running = False

        # --- Hook the close button here ---
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        """redraw all graphichs in the window."""
        self.root.update_idletasks() # handle any pending geometry changes/evenst
        self.root.update()           # refreshh the window with the new visuals

    def wait_for_close(self):
        """Keep the window open until closed."""
        self.running = True
        while self.running:
            self.redraw()
        print("Window closed...")

    def close(self):
        """Close the window and stop the loop."""
        self.running = False
        self.root.destroy()

    def draw_line(self, line, fill_color):
        line.draw(self.canvas, fill_color)

class Point:
    def __init__(self, x: int, y: int):
        """A point on the screen.
        x = horizontal pixel position (0 is left edge)
        y = vertical pixel position (0 is top edge)
        """
        self.x = x
        self.y = y

class Line:
    def __init__(self, p1: Point, p2: Point):
        """A line segment between two points."""
        self._p1 = p1
        self._p2 = p2

    def draw(self, canvas, fill_color: str):
        """Draw the line on the given Tkinter canvas."""
        canvas.create_line(
            self._p1.x, self._p1.y,
            self._p2.x, self._p2.y,
            fill=fill_color,
            width=2
        )

