"""Handle input."""
from elements import Element, ELEMENTS
import config
import pygame

class Controls:
    def __init__(self, grid):
        self.paused: bool = False
        self.selected = Element.SAND
        self.radius = config.DEFAULT_BRUSH_RADIUS
        self.grid = grid
        self.last_pos = None
        self.current_tickrate = config.DEFAULT_TICKRATE

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.paused = not self.paused
            elif event.key == pygame.K_c:
                self.grid.clear()
            else:
                for element, spec in ELEMENTS.items():
                    if event.unicode == spec.hotkey:
                        self.selected = element
        elif event.type == pygame.MOUSEWHEEL:
            self.radius += event.y
            self.radius = max(config.MIN_BRUSH_RADIUS,
                              min(self.radius, config.MAX_BRUSH_RADIUS))
    def update_mouse(self):
        x, y = pygame.mouse.get_pos()
        x, y = x // config.CELL_SIZE, y // config.CELL_SIZE
        if pygame.mouse.get_pressed()[0]:
            self.grid.line(x,y,self.last_pos,self.radius, self.selected)
            self.last_pos = (x,y)
        elif pygame.mouse.get_pressed()[2]:
            self.grid.line(x,y,self.last_pos,self.radius, Element.EMPTY)
            self.last_pos = (x,y)
        else:
            self.last_pos = None
        return x,y
