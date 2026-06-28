import pygame
import random
from constants import *
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float,) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if(self.radius <= ASTEROID_MIN_RADIUS): return
        
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        child_asteroid1_velocity = self.velocity.rotate(random_angle)
        child_asteroid2_velocity = self.velocity.rotate(-random_angle)
        child_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS
        child_asteroid1 = Asteroid(self.position.x, self.position.y, child_asteroids_radius)
        child_asteroid2 = Asteroid(self.position.x, self.position.y, child_asteroids_radius)
        child_asteroid1.velocity = child_asteroid1_velocity * 1.2
        child_asteroid2.velocity = child_asteroid2_velocity * 1.2