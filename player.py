from constants import *
from circleshape import *
import pygame
from shot import *
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        lis = self.triangle()
        print(lis)
        pygame.draw.polygon(screen, "white", lis, LINE_WIDTH)
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self,dt):
        keys = pygame.key.get_pressed()
        self.shot_cooldown -= dt

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)
        
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)
        
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self,dt):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_speedvector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_speedvector
    
    def shoot(self):
         if self.shot_cooldown <= 0:   
            sht_vector = Shot(self.position.x, self.position.y)
            direction = pygame.Vector2(0,1)
            direction_rotate = direction.rotate(self.rotation)
            direction_rotate_shootspeed = direction_rotate * PLAYER_SHOOT_SPEED
            sht_vector.velocity = direction_rotate_shootspeed
            self.shot_cooldown = 0.3        
            










    
    



