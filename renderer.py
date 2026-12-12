"""Rendering pipeline for scaling simulation and drawing the UI."""

import pygame
import config


class Renderer:
    def __init__(self) -> None:
        self.canvas = pygame.Surface((config.GRID_W, config.GRID_H))
        self.canvas.fill(config.BG_COLOR)
        self.ui = pygame.Rect(0, config.CANVAS_H, config.CANVAS_W, config.CONTROL_PANEL_H)

    def render(self, screen: pygame.Surface):
        scaled = pygame.transform.scale(self.canvas, (config.CANVAS_W, config.CANVAS_H))
        screen.blit(scaled, (0,0))
        pygame.draw.rect(screen, config.UI_BG_COLOR, self.ui)
