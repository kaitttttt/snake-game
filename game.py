import pygame
import sys
import time

import settings
import snake
import food


# Инициализация игры
def init_game():
    check_errors = pygame.init()

    if check_errors[1] > 0:
        print(f'[!] Had {check_errors[1]} errors when initialising game')
        sys.exit(-1)
    else:
        print('[+] Game successfully initialised')

    pygame.display.set_caption('Snake Eater')

    game_window = pygame.display.set_mode(
        (settings.frame_size_x, settings.frame_size_y)
    )

    fps_controller = pygame.time.Clock()

    return game_window, fps_controller


# Отображение счёта
score = 0


def show_score(game_window, choice, color, font, size):
    score_font = pygame.font.SysFont(font, size)
    score_surface = score_font.render(
        'Score : ' + str(score), True, color
    )
    score_rect = score_surface.get_rect()

    if choice == 1:
        score_rect.midtop = (settings.frame_size_x / 10, 15)
    else:
        score_rect.midtop = (
            settings.frame_size_x / 2,
            settings.frame_size_y / 1.25
        )

    game_window.blit(score_surface, score_rect)


# Завершение игры
def game_over(game_window):
    my_font = pygame.font.SysFont('times new roman', 90)
    game_over_surface = my_font.render(
        'YOU DIED', True, settings.red
    )

    game_over_rect = game_over_surface.get_rect()
    game_over_rect.midtop = (
        settings.frame_size_x / 2,
        settings.frame_size_y / 4
    )

    game_window.fill(settings.black)
    game_window.blit(game_over_surface, game_over_rect)

    show_score(
        game_window, 0, settings.red, 'times', 20
    )

    pygame.display.flip()
    time.sleep(3)

    pygame.quit()
    sys.exit()


# Обработка нажатий клавиш
def handle_events():
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP or event.key == ord('w'):
                snake.change_direction('UP')

            elif event.key == pygame.K_DOWN or event.key == ord('s'):
                snake.change_direction('DOWN')

            elif event.key == pygame.K_LEFT or event.key == ord('a'):
                snake.change_direction('LEFT')

            elif event.key == pygame.K_RIGHT or event.key == ord('d'):
                snake.change_direction('RIGHT')

            elif event.key == pygame.K_ESCAPE:
                pygame.event.post(
                    pygame.event.Event(pygame.QUIT)
                )


# Проверка столкновений
def check_collisions(snake_pos, snake_body, game_window):
    if (snake_pos[0] < 0 or
        snake_pos[0] > settings.frame_size_x - 10):
        game_over(game_window)

    if (snake_pos[1] < 0 or
        snake_pos[1] > settings.frame_size_y - 10):
        game_over(game_window)

    for block in snake_body[1:]:
        if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
            game_over(game_window)


# Основной игровой процесс
def run_game():
    global score

    game_window, fps_controller = init_game()

    food_pos = food.create_food(
        settings.frame_size_x,
        settings.frame_size_y
    )

    while True:

        # Обработка событий
        handle_events()

        # Движение змейки
        snake.move_snake()

        snake_pos = snake.snake_pos
        snake_body = snake.snake_body

        # Проверка поедания еды
        if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
            score += 1

            food_pos = food.create_food(
                settings.frame_size_x,
                settings.frame_size_y
            )
        else:
            snake_body.pop()

        # Отрисовка объектов
        game_window.fill(settings.black)

        snake.draw_snake(
            game_window, settings.green, pygame
        )

        food.draw_food(
            game_window, food_pos, settings.white, pygame
        )

        # Проверка столкновений
        check_collisions(
            snake_pos, snake_body, game_window
        )
        # Отображение счёта
        show_score(
            game_window, 1, settings.white, 'consolas', 20
        )

        # Обновление экрана
        pygame.display.update()

        # Скорость игры
        fps_controller.tick(settings.difficulty)