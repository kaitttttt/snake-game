import random

# Создание еды в случайном месте
def create_food(frame_size_x, frame_size_y):
    return [
        random.randrange(1, frame_size_x // 10) * 10,
        random.randrange(1, frame_size_y // 10) * 10
    ]


# Отрисовка еды
def draw_food(game_window, food_pos, white, pygame):
    pygame.draw.rect(
        game_window,
        white,
        pygame.Rect(food_pos[0], food_pos[1], 10, 10)
    )