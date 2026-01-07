import pygame
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *
import sys
from circleshape import *
from shot import *


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock1 = pygame.time.Clock()
    dt = 0
    
    x = SCREEN_WIDTH /2
    y = SCREEN_HEIGHT /2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    A1 = AsteroidField()
    setplayer = Player(x,y)


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for ast in asteroids:
            if setplayer.collides_with(ast):
                log_event("player_hit")
                print(f"Game over!")
                sys.exit()
        screen.fill("black")

        for obj in drawable:
            obj.draw(screen) 
        for ast in asteroids:
            for shot in shots:
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()
        pygame.display.flip()
        dt = clock1.tick(60)/1000

if __name__ == "__main__":
    main()
