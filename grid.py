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
        i1 = y1 * self.width + x1
        i2 = y2 * self.width + x2
        self.cells[i1], self.cells[i2] = self.cells[i2], self.cells[i1]
    def clear(self):
        for x in range(0,self.width):
            for y in range(0,self.height):
                self.set_cell(x,y,Element.EMPTY)