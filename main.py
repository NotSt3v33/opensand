"""Main loop."""

import pygame

import config
import controls
import grid
import renderer
from elements import Element


def main() -> None:
    """Main event and render loop."""
    pygame.init()
    window = pygame.display.set_mode((config.WINDOW_W,config.WINDOW_H))
    clock = pygame.time.Clock()
    pygame.display.set_caption("opensand")
    world = grid.Grid(config.GRID_W, config.GRID_H)
    r = renderer.Renderer(world)
    ctrl = controls.Controls(world)

    running = True
    while running:
        if not ctrl.paused:
            world.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                ctrl.handle_event(event)
        x,y = ctrl.update_mouse()
        radius = ctrl.radius
        r.render(window,x,y,radius)
        pygame.display.flip()
        pygame.display.set_caption(f"opensand FPS: {clock.get_fps():.0f}")
        clock.tick(config.TARGET_FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
