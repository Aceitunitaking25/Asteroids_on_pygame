import pygame
import sys
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')

    #Getting a new GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    #Creating an object of the class Clock
    clock = pygame.time.Clock()
    dt = 0

    '''
    Groups are containers designed to update and manage multiple sprites
    at the same time, avoiding using multiple loops to do the same task
    to multiple sprites, and even draw them all at the same time too.
    pygame gives optimized features to make the code readable, like 
    .draw(), or .groupcollide()
    '''
    #Objects that can be updated   
    updatable = pygame.sprite.Group()
    #Objects that can be drawn
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Adding Player class to the groups so a player sprite is
    #automatically added when is created
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    #asteroidfield is not drawable, and it is not an asteroid itself
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,drawable, updatable)

    asteroidfield = AsteroidField()  # noqa: F841


    '''
    If you define the player inside the loop, it will create a new
    player object each time, making it impossible to make anything
    with it
    '''
    #Instantiating Player object  in the middle of the screen
    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    player = Player(x,y)

    #Creating game loop
    while True:
        log_state()
        #Make the close button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        '''
        delta time
        Amount of time that has passed since the last frame was drawn
        It helps to regulate the frame rate by making it consistent
        If is not used, the game will run at an uncontrolled speed
        '''
        dt = clock.tick(60) / 1000

        #Iterating on the asteroids group 
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print('Game over!')
                sys.exit()


        #Loop to check if any asteroid had collide with a shot
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        #Loops over all 'drawables' and .draw() them individually
        for sprite in drawable:
            sprite.draw(screen)

        #This makes the updatable group to update
        updatable.update(dt)


        pygame.display.flip()

if __name__ == "__main__":
    main()