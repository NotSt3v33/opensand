"""Main loop."""

import pygame
import config
import renderer



def main() -> None:
    pygame.init()
    window = pygame.display.set_mode((config.WINDOW_W,config.WINDOW_H))
    clock = pygame.time.Clock()
    pygame.display.set_caption("opensand")
    r = renderer.Renderer()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        r.render(window)
        pygame.display.flip()
        clock.tick(config.TARGET_FPS)
    pygame.quit()

if __name__ == "__main__":
    main()