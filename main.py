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

    #test placement
    world.set_cell(67,69,Element.SAND)
    #check corners
    world.set_cell(0, 0, Element.SAND)
    world.set_cell(0, 149, Element.SAND)
    world.set_cell(199, 0, Element.SAND)
    world.set_cell(199, 149, Element.SAND)

    for y in range(10, 140):
        for x in range(70, 130):
            world.set_cell(x, y, Element.SAND)
    for y in range(10, 149):
        world.set_cell(0, y, Element.SAND)
    for y in range(10, 149):
        world.set_cell(199, y, Element.SAND)

    #end of test

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                ctrl.handle_event(event)
        x,y = ctrl.update_mouse()
        radius = ctrl.radius

        world.update()
        r.render(window,x,y,radius)
        pygame.display.flip()
        pygame.display.set_caption(f"opensand FPS: {clock.get_fps():.0f}")
        clock.tick(config.TARGET_FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
