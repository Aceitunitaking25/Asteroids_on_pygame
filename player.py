from constants import PLAYER_RADIUS
from circleshape import CircleShape
import pygame

class Player(CircleShape):

    def __init__(self,x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
    
    #The hitbox will be a circle, but the apparence will be a triangle
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    #Overwriting the parent's method draw()
    def draw(self, screen, list_of_points):
        #screen refers to a screen object to draw on
        #polygon(surface, color, points, width)
        pygame.draw.polygon(screen, 'white', list_of_points, 2)