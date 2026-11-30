import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE


def generate_random_food_position():
    # Вычисляем количество ячеек по горизонтали и вертикали
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE

    # Генерируем случайные координаты с учётом размера ячейки
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE

    return (food_x, food_y)