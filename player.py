from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, LINE_WIDTH, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from circleshape import CircleShape
from shot import Shot
import pygame

class Player(CircleShape):

    def __init__(self,x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown_timer = 0
    
    #The hitbox will be a circle, but the apparence will be a triangle
    def triangle(self):
        #head ot the player
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    #Overwriting the parent's method draw()
    def draw(self, screen):
        #screen refers to a screen object to draw on
        #polygon(surface, color, points, width)
        list_of_points = self.triangle()
        pygame.draw.polygon(screen, 'white', list_of_points, LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
        return self.rotation

    def move(self, dt):
        #unit vector pointing from (0,0) to (0,1)
        #Initial direction
        unit_vector = pygame.Vector2(0,1)
        #rotating unit_vector to players rotation, so it is pointing the same direction
        #Alings the vector head to player's head
        rotated_vector = unit_vector.rotate(self.rotation)
        #vector is the length the player should move in that frame
        #Distance for the player to move (measured in pixels)
        rotate_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        #Adding the vector to player's pos to move them
        #Updating the position of the player
        self.position += rotate_with_speed_vector

    def shoot(self):
        shot = Shot(self.position)
        velocity = pygame.Vector2(0,1) 
        rotated_vector = velocity.rotate(self.rotation)
        rotate_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        shot.velocity = rotate_with_speed_vector
        return shot

    #Overwriting the parent's method update
    def update(self, dt):
        #This method returns boolean values
        keys = pygame.key.get_pressed()
        self.shoot_cooldown_timer -= dt
        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)
        
        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            #This prevents the shoot to appear multiple times in a row
            if self.shoot_cooldown_timer <= 0:
                self.shoot()
                self.shoot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS