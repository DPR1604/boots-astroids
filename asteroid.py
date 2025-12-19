import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    def split(self):
        self.kill()
        if self.radius <=ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        randomAngle = random.uniform(20, 50)
        a = self.velocity.rotate(randomAngle)
        b = self.velocity.rotate(-randomAngle)
        newRadius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, newRadius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroid(self.position.x, self.position.y, newRadius)
        asteroid.velocity = b * 1.2


    def update(self, dt):
        self.position += self.velocity * dt
