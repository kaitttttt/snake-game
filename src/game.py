import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_SPEED
from food import generate_random_food_position


class Game:
    def init(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        pygame.display.set_caption("Snake Eater")
        self.clock = pygame.time.Clock()

        self.food_position = generate_random_food_position()
        print("Координаты еды:", self.food_position)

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