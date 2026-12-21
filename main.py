import pygame
from constants import *
from logger import *
from player import *
from asteroidfield import *
import sys
from shot import *

def main():
    pygame.init()
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()    
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable,drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids, updatable, drawable)

    Shot.containers = (shots, updatable, drawable)

    AsteroidField.containers = (updatable)
    AsteroidField()
    while True:
        log_state()
        screen.fill("black")

        for drawn in drawable:
            drawn.draw(screen)
        
        updatable.update(dt)

        for obj in asteroids:                           # obj is each individual asteroid
            if player.collides_with(obj):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot_pellet in shots:                   # shot_pellet is one shot
                if shot_pellet.collides_with(obj):
                    obj.split()
                    shot_pellet.kill()
                    log_event("asteroid_shot")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
