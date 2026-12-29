"""Constants."""


# Display and rendering dimensions
GRID_W: int = 200
GRID_H: int = 150
CELL_SIZE: int = 4

CANVAS_W: int = GRID_W * CELL_SIZE
CANVAS_H: int = GRID_H * CELL_SIZE
CONTROL_PANEL_H: int = 60
WINDOW_W: int = CANVAS_W
WINDOW_H: int = CANVAS_H + CONTROL_PANEL_H

# Simulation
TARGET_FPS: int = 60
DEFAULT_TICKRATE: int = 60
MIN_TICKRATE: int = 30
MAX_TICKRATE: int = 120
FIRE_SPREAD_CHANCE: float = 0.01

# Default brush parameters
DEFAULT_BRUSH_RADIUS: int = 3
MIN_BRUSH_RADIUS: int = 0
MAX_BRUSH_RADIUS: int = 15

# UI settings
BG_COLOR: tuple[int, int, int] = (18, 18, 18)
UI_BG_COLOR: tuple[int, int, int] = (30, 30, 30)
PREVIEW_COLOR: tuple[int, int, int] = (200, 200, 200)
