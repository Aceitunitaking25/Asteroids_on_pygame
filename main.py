import pygame
from constants import *
from logger import log_state
from player import Player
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
        player.update(dt)
        player_coordinates = player.triangle()
        player.draw(screen,player_coordinates)

        pygame.display.flip()

if __name__ == "__main__":
    main()
