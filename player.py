from circleshape import *
from constants import *
from shot import *
import pygame

class Player(CircleShape):

    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0
    
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(),LINE_WIDTH)

    def rotate(self,dt) -> None:
        self.rotation += PLAYER_TURN_SPEED*dt
    
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        dt_neg = dt*-1

        if keys[pygame.K_a]:
            self.rotate(dt) # left, rotate clockwise
        if keys[pygame.K_d]:
            self.rotate(dt_neg) # right, rotate counterclockwise
        if keys[pygame.K_w]:
            self.move(dt) # move up
        if keys[pygame.K_s]:
            self.move(dt_neg) # move down
        
        if keys[pygame.K_SPACE]:
            self.shoot_timer -= dt
            self.shoot()
        
    
    def move(self, dt) -> None:
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        shot = Shot(self.position.x,self.position.y)
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        shot.velocity = rotated_with_speed_vector