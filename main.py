
from player import Player
import pygame
from constants import *
from logger import log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from logger import log_event
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    
    dt = 0
    player = Player(640, 360)
    updatable.update(dt)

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

        updatable.update(dt)   # 👈 movement logic
        
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        
        for obj in drawable:
            obj.draw(screen)
        # refresh screen
        pygame.display.flip()

        # limit FPS to 60 and calculate delta time
        dt = clock.tick(60) / 1000

        # temporary debug (REMOVE after testing)
        print(dt)
        
        player.draw(screen)
    
    

if __name__ == "__main__":
    main()
