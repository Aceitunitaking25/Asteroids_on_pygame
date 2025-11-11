import pygame

'''
Detecting collitions between circles and triangles is hard, 
so the player and all the asteroids will be circles

In the following code, the CircleShape class will inherit from Sprite
to represent objects in the game that are treated as circles


NOTe: Sprite is a base class that represents visual objects
'''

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

    '''
    For collision detection, we must calculate the distance between the
    center of the two circles, and the sum of the two radius
    If the distance is less that the sum, the circles are colliding
    '''

    def collides_with(self, other_circle):
        distance_between_circles = self.position.distance_to(other_circle.position)
        sum_of_radius = self.radius + other_circle.radius 
        return sum_of_radius >= distance_between_circles
        