'''
Detecting collitions between circles and triangles is hard, 
so the player and all the asteroids will be circles

In the following code, the CircleShape class will inherit from Sprite
to represent objects in the game that are treated as circles


NOTe: Sprite is a base class that represents visual objects
'''

import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, 'containers'):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0,0)
        self.radius = radius

    def draw(self, screen):
        #sub-classes must override
        pass
    
    def update(self, dt):
        #sub-classes must override
        pass