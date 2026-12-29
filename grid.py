import random

import config
from elements import Element, State, ELEMENT_STATE, ELEMENT_DENSITY, ELEMENT_LIFETIME, ELEMENT_FLAMMABLE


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
        self.lifetime: list[int] = height * width * [-1]
        self.tick: int = 0
        self.indexes = list(range(0, self.width))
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
        if self.in_bounds(x, y):
            self.cells[y * self.width + x] = value
            self.lifetime[y * self.width + x] = random.randint(*ELEMENT_LIFETIME[self.get_cell(x,y)])
            self.last_update[y * self.width + x] = self.tick
    def circle(self,x, y, radius, value):
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if dx**2 + dy**2 <= (radius + 0.5)**2:
                    if value == Element.EMPTY or self.is_free(x+dx,y+dy):
                        self.set_cell(x+dx, y+dy, value)
    def line(self,x,y,last_pos, radius, value):
        if last_pos is None:
            self.circle(x,y,radius,value)
        else:
            dx = x - last_pos[0]
            dy = y - last_pos[1]
            steps = max(abs(dx),abs(dy))
            if steps == 0:
                self.circle(x,y,radius,value)
                return
            for i in range(0,steps+1):
                self.circle(round(last_pos[0] + dx * i / steps), round(last_pos[1] + dy*i / steps), radius, value)

    def swap_cells(self, x1: int, y1: int, x2: int, y2: int):
        """Swaps values in two cells at given coordinates."""
        i1: int = y1 * self.width + x1
        i2: int = y2 * self.width + x2
        self.cells[i1], self.cells[i2] = self.cells[i2], self.cells[i1]
        self.last_update[i1], self.last_update[i2] = self.tick, self.tick
        self.lifetime[i1], self.lifetime[i2] = self.lifetime[i2], self.lifetime[i1]
    def clear(self):
        for x in range(0,self.width):
            for y in range(0,self.height):
                self.set_cell(x,y,Element.EMPTY)
                self.last_update[y * self.width + x] = 0
    def is_free(self,x,y):
        return self.in_bounds(x,y) and self.get_cell(x,y) == Element.EMPTY
    def powder(self,x,y):
        if self.can_move(x,y,x, y + 1):
            self.swap_cells(x, y, x, y + 1)
        else:
            directions = []
            if self.can_move(x,y,x + 1, y + 1):
                directions.append(1)
            if self.can_move(x,y,x - 1, y + 1):
                directions.append(-1)
            if directions:
                direction = random.choice(directions)
                self.swap_cells(x, y, x + direction, y + 1)
    def liquid(self,x,y):
        if self.can_move(x, y, x, y + 1):
            self.swap_cells(x, y, x, y + 1)
        else:
            directions = []
            if self.can_move(x,y,x + 1, y + 1):
                directions.append((1,1))
            if self.can_move(x,y,x - 1, y + 1):
                directions.append((-1,1))
            if not directions:
                if self.is_free(x + 1, y):
                    directions.append((1,0))
                if self.is_free(x - 1, y):
                    directions.append((-1,0))
            if directions:
                direction = random.choice(directions)
                self.swap_cells(x, y, x + direction[0], y + direction[1])
    def gas(self,x,y):
        if self.can_move(x, y, x, y - 1):
            self.swap_cells(x, y, x, y - 1)
        else:
            directions = []
            if self.can_move(x,y,x + 1, y - 1):
                directions.append((1,-1))
            if self.can_move(x,y,x - 1, y - 1):
                directions.append((-1,-1))
            if not directions:
                if self.is_free(x + 1, y):
                    directions.append((1,0))
                if self.is_free(x - 1, y):
                    directions.append((-1,0))
            if directions:
                direction = random.choice(directions)
                self.swap_cells(x, y, x + direction[0], y + direction[1])
    def can_move(self,x1,y1,x2,y2):
        if not self.in_bounds(x2,y2):
            return False
        if x1 != x2:
            if ELEMENT_STATE[self.get_cell(x2, y1)] == State.SOLID:
                return False
        dest = self.get_cell(x2,y2)
        dest_density = ELEMENT_DENSITY[dest]
        if ELEMENT_STATE[dest] in (State.POWDER, State.SOLID):
            return False
        if self.last_update[y2 * self.width + x2] == self.tick and ELEMENT_STATE[dest] != State.EMPTY:
            return False
        #going down, need bigger density
        orig_density = ELEMENT_DENSITY[self.get_cell(x1,y1)]
        if y2 > y1 and orig_density>dest_density:
            return True
        elif y2 < y1 and orig_density<dest_density:
            return True
        return False
    def react(self,x,y):
        if self.get_cell(x,y) == Element.FIRE:
            for dx in range(-1,2):
                for dy in range(-1,2):
                    if not self.in_bounds(x+dx,y+dy) or self.last_update[(y+dy) * self.width + x+dx] == self.tick:
                        continue
                    if ELEMENT_FLAMMABLE[self.get_cell(x+dx,y+dy)] and random.random() < config.FIRE_SPREAD_CHANCE:
                        self.set_cell(x+dx,y+dy,Element.FIRE)
                    elif self.get_cell(x+dx,y+dy) == Element.WATER:
                        self.set_cell(x+dx,y+dy, Element.STEAM)
                        self.set_cell(x,y, Element.EMPTY)
                        return True

    def update(self):
        self.tick += 1
        for y in range(self.height-1, -1, -1):
            random.shuffle(self.indexes)
            for x in self.indexes:
                current = self.get_cell(x,y)
                ind = y*self.width + x
                if (current == Element.EMPTY or
                        self.last_update[ind] == self.tick):
                    continue
                if self.lifetime[ind] != -1:
                    if self.lifetime[ind] == 0:
                        self.set_cell(x,y,Element.EMPTY)
                        continue
                    else:
                        self.lifetime[ind]-=1

                if self.react(x,y):
                    continue
                if ELEMENT_STATE[current] == State.POWDER:
                    self.powder(x,y)
                elif ELEMENT_STATE[current] == State.LIQUID:
                    self.liquid(x,y)
                elif ELEMENT_STATE[current] == State.GAS:
                    self.gas(x,y)
