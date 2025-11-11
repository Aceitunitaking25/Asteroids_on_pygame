import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, surface):
        #This function accepts the surface to draw on, color, center, radius, and width of the line
        pygame.draw.circle(surface, 'white', self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        #The asteroids move in a straight line at constant speed
        self.position += self.velocity * dt