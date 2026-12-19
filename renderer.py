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
        self.grid = grid

    def render(self, screen: pygame.Surface, pr_x, pr_y, pr_radius):
        """Scale the simulation and draw the UI panel."""
        with pygame.PixelArray(self.canvas) as px:
            for x in range(0, self.grid.width):
                for y in range(0, self.grid.height):
                    px[x, y] = elements.ELEMENT_COLORS[self.grid.get_cell(x, y)]
        scaled = pygame.transform.scale(self.canvas, (config.CANVAS_W,
                                                      config.CANVAS_H))
        screen.blit(scaled, (0,0))
        pr_x = pr_x * config.CELL_SIZE + config.CELL_SIZE // 2
        pr_y = pr_y * config.CELL_SIZE + config.CELL_SIZE // 2
        pygame.draw.circle(screen, config.PREVIEW_COLOR, (pr_x,pr_y), (pr_radius + 0.5) * config.CELL_SIZE, width=1)
        pygame.draw.rect(screen, config.UI_BG_COLOR, self.ui)

