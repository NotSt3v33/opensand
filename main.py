"""Main loop."""

import pygame

import config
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

    #test placement
    world.cells[5 * world.width + 5] = Element.SAND
    world.set_cell(67,69,Element.SAND)
    #check corners
    world.set_cell(0, 0, Element.SAND)
    world.set_cell(0, 149, Element.SAND)
    world.set_cell(199, 0, Element.SAND)
    world.set_cell(199, 149, Element.SAND)
    #end of test

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        r.render(window, world)
        pygame.display.flip()
        clock.tick(config.TARGET_FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
