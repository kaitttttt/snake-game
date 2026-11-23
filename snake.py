# Начальное положение змейки
snake_pos = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]

# Начальное направление
direction = 'RIGHT'
change_to = direction


# Изменение направления движения
def change_direction(new_direction):
    global direction, change_to

    if new_direction == 'UP' and direction != 'DOWN':
        change_to = 'UP'
    elif new_direction == 'DOWN' and direction != 'UP':
        change_to = 'DOWN'
    elif new_direction == 'LEFT' and direction != 'RIGHT':
        change_to = 'LEFT'
    elif new_direction == 'RIGHT' and direction != 'LEFT':
        change_to = 'RIGHT'


# Движение змейки
def move_snake():
    global snake_pos, direction, snake_body

    direction = change_to

    if direction == 'UP':
        snake_pos[1] -= 10
    elif direction == 'DOWN':
        snake_pos[1] += 10
    elif direction == 'LEFT':
        snake_pos[0] -= 10
    elif direction == 'RIGHT':
        snake_pos[0] += 10

    snake_body.insert(0, list(snake_pos))


# Отрисовка змейки
def draw_snake(game_window, green, pygame):
    for pos in snake_body:
        pygame.draw.rect(
            game_window,
            green,
            pygame.Rect(pos[0], pos[1], 10, 10)
        )