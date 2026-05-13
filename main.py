
from player import Player
import pygame
from constants import *
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock()
    dt = 0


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

        player.update(dt)   # 👈 movement logic
        player.draw(screen) # 👈 render

        # refresh screen
        pygame.display.flip()

        # limit FPS to 60 and calculate delta time
        dt = clock.tick(60) / 1000

        # temporary debug (REMOVE after testing)
        print(dt)
        
        player.draw(screen)
        

if __name__ == "__main__":
    main()
