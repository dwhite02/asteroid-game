import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    # pygame.display.set_caption("Asteroids")

    # clock = pygame.time.Clock()

    while running:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("black")

        # flip() the display to put your work on screen
        pygame.display.flip()

if __name__ == "__main__":
    main()
