"""Main loop."""

import pygame

import config
import controls
import grid
import renderer


def main() -> None:
    """Main event and render loop."""
    pygame.init()
    window = pygame.display.set_mode((config.WINDOW_W,config.WINDOW_H))
    clock = pygame.time.Clock()
    pygame.display.set_caption("opensand")
    world = grid.Grid(config.GRID_W, config.GRID_H)
    r = renderer.Renderer(world)
    ctrl = controls.Controls(world)
    accumulator = 0
    running = True
    delta = 0
    while running:
        if not ctrl.paused:
            accumulator += delta
            steps = 0 # this frame
            tick_time = 1000 / ctrl.current_tickrate
            while accumulator >= tick_time:
                world.update()
                steps += 1
                accumulator -= tick_time
                if steps >= 3:
                    accumulator = 0
                    break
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
        delta = clock.tick(config.TARGET_FPS) # returns in ms
    pygame.quit()

if __name__ == "__main__":
    main()
