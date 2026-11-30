import pygame
from config import SCREEN_WIDTH, SNAKE_SPEED


class Game:
    def init(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, 480)
        )

        pygame.display.set_caption("Snake Eater")
        self.clock = pygame.time.Clock()

    def run(self):
        self.init()

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.screen.fill((0, 0, 0))
            pygame.display.update()

            self.clock.tick(SNAKE_SPEED)

        pygame.quit()