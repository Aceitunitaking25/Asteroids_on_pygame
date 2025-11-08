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
    #delta time
    # amount of time that has passed since the last frame was drawn
    dt = 0

    #Creating game loop
    while True:
        log_state()
        #Make the close button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        
        #Instantiating Player object  in the middle of the screen
        x = SCREEN_WIDTH/2
        y = SCREEN_HEIGHT/2
        player = Player(x,y)
        player_coordinates = player.triangle()
        player.draw(screen,player_coordinates)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
