import random

from elements import Element


class Grid:
    """Make a grid using a flat list with access to cell at y*width + x.
    A flat list is faster in this situation than two dimension because it is
    the same order as pygame surface stores pixels, and swapping is faster
    than 2d arrays. We will need to check for x going out of range, because it
    will move to the adjacent row instead of failing.
    """

    def __init__(self, width: int, height: int) -> None:
        """Create the grid and store values"""
        self.width: int = width
        self.height: int  = height
        self.cells: list[int] = height * width * [Element.EMPTY]
        self.last_update: list[int] = height * width * [0]
        self.tick: int = 0
    def in_bounds(self, x: int, y:int) -> bool:
        """Checks if cell is out of bounds."""
        if 0 <= x < self.width and 0 <= y < self.height:
            return True
        else:
            return False
    def get_cell(self, x:int, y: int) -> int:
        """Returns the value stored in cell at given coordinates."""
        return self.cells[y * self.width + x]
    def set_cell(self, x: int, y: int, value: int):
        """Sets the value inside cel;"""
        self.cells[y * self.width + x] = value

    def swap_cells(self, x1: int, y1: int, x2: int, y2: int):
        """Swaps values in two cells at given coordinates."""
        i1: int = y1 * self.width + x1
        i2: int = y2 * self.width + x2
        self.cells[i1], self.cells[i2] = self.cells[i2], self.cells[i1]
        self.last_update[i1], self.last_update[i2] = \
            (self.last_update[i2], self.last_update[i1])
    def clear(self):
        for x in range(0,self.width):
            for y in range(0,self.height):
                self.set_cell(x,y,Element.EMPTY)
    def update(self):
        self.tick += 1
        for y in range(self.height-1, -1, -1):
            indexes = list(range(0,self.width))
            random.shuffle(indexes)
            for x in indexes:
                current = self.get_cell(x,y)
                if self.in_bounds(x,y+1):
                    if current == Element.SAND:
                        if self.get_cell(x, y + 1) == Element.EMPTY:
                            self.swap_cells(x, y, x, y + 1)
                            self.last_update[(y+1)*self.width + x] = self.tick
                        else:
                            bottom_right = False
                            bottom_left = False
                            direction = 0
                            if self.in_bounds(x+1,y+1):
                                if self.get_cell(x+1,y+1) == Element.EMPTY:
                                    bottom_right = True
                                    direction = 1
                            if self.in_bounds(x-1,y+1):
                                if self.get_cell(x-1,y+1) == Element.EMPTY:
                                    bottom_left = True
                                    direction = -1
                            if bottom_right and bottom_left:
                                direction = random.choice([-1,+1])
                            if direction:
                                self.swap_cells(x, y, x + direction, y + 1)
                                self.last_update[(y+1)*self.width + x
                                                 + direction] = self.tick