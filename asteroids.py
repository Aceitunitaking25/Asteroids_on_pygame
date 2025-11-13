import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, surface):
        #This function accepts the surface to draw on, color, center, radius, and width of the line
        pygame.draw.circle(surface, 'white', self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        #The asteroids move in a straight line at constant speed
        self.position += self.velocity * dt

    '''
    Large asteroids split into two medium
    Medium asteroids split into two small asteroids
    Small asteroids disappear when destroyed
    After spliting, new asteroids move faster
    After spliting, the new smaller asteroids move in new random directions
    '''
    def split(self):
        #Asteroid is always destroyed, but sometimes spawn new smaller ones
        self.kill()
        #Smaller asteroid case:
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            #New asteroids direction
            log_event("asteroid_split")
            random_direction = random.uniform(20,50)
            new_asteroids_vector_1 = self.velocity.rotate(random_direction)
            #The second new asteroid go oposite
            new_asteroids_vector_2 = self.velocity.rotate(-random_direction)
            #Radius of the asteroid that was splited:
            old_radius = self.radius
            radius_smaller_asteroids = old_radius - ASTEROID_MIN_RADIUS
            #Creating the new asteroids
            smaller_asteroid_1 = Asteroid(self.position.x,self.position.y,radius_smaller_asteroids)
            smaller_asteroid_2 = Asteroid(self.position.x,self.position.y,radius_smaller_asteroids)
            #Configuring velocity and making them move faster
            smaller_asteroid_1.velocity = new_asteroids_vector_1 * 1.2
            smaller_asteroid_2.velocity = new_asteroids_vector_2 * 1.2

