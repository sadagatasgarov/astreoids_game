import pygame
from constants import *
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        # log state (no arguments)
        log_state()

        # event processing
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass

        # draw
        screen.fill("black")

        # refresh screen
        pygame.display.flip()



if __name__ == "__main__":
    main()
