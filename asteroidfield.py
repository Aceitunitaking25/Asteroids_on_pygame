import pygame
import random
from asteroids import Asteroid
from constants import ASTEROID_MAX_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH, ASTEROID_SPAWN_RATE_SECONDS, ASTEROID_KINDS, ASTEROID_MIN_RADIUS

#Logic for spawning new asteroids
class AsteroidField(pygame.sprite.Sprite):
    '''
        edges[0] returns a vector that defines the direction of the asteroid to move
        edges[1] returns a vector that defines the position of the asteroid
        edges[1] also considers the radius of the asteroid, so it spawns out
        of the screen
        '''
    edges = [
        [
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),
        ],
        [
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ],
        [
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        [
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ],
    ]

    def __init__(self):
        #timer and adding instances to the containers of the class
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.spawn_timer = 0.0

    def spawn(self, radius, position, velocity):
        #this method acepts a position as a Vector2
        asteroid = Asteroid(position.x, position.y, radius)
        #inherits from circleshape
        asteroid.velocity = velocity

    def update(self, dt):
        self.spawn_timer += dt
        #Checks if it is time to spawn an asteroid
        if self.spawn_timer > ASTEROID_SPAWN_RATE_SECONDS:
            self.spawn_timer = 0

            # spawn a new asteroid at a random edge
            edge = random.choice(self.edges)
            speed = random.randint(40, 100)
            #multiplied by a vector
            velocity = edge[0] * speed
            #Adding variance to the angle of movement
            velocity = velocity.rotate(random.randint(-30, 30))
            #Random position on the screen
            position = edge[1](random.uniform(0, 1))
            #size
            kind = random.randint(1, ASTEROID_KINDS)
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)