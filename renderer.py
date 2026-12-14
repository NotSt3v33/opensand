"""Rendering pipeline for scaling simulation and drawing the UI."""

import pygame

import config
import elements

class Renderer:
    """Manage grid surface and render frames to display."""

    def __init__(self,grid) -> None:
        self.canvas = pygame.Surface((grid.width, grid.height))
        self.canvas.fill(config.BG_COLOR)
        self.ui = pygame.Rect(0, config.CANVAS_H, config.CANVAS_W,
                                config.CONTROL_PANEL_H)

    def render(self, screen: pygame.Surface, grid):
        """Scale the simulation and draw the UI panel."""
        with pygame.PixelArray(self.canvas) as px:
            for x in range(0, grid.width):
                for y in range(0, grid.height):
                    px[x, y] = elements.ELEMENT_COLORS[grid.get_cell(x, y)]
        scaled = pygame.transform.scale(self.canvas, (config.CANVAS_W,
                                                      config.CANVAS_H))
        screen.blit(scaled, (0,0))
        pygame.draw.rect(screen, config.UI_BG_COLOR, self.ui)
                
