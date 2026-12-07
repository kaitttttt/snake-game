import pygame
from config import CELL_SIZE


class Snake:
    def __init__(self):
        # Начальное тело змейки из трёх сегментов
        self.body = [
            [100, 100],
            [100 - CELL_SIZE, 100],
            [100 - (2 * CELL_SIZE), 100]
        ]

        # Начальное направление движения — вправо
        self.direction = [CELL_SIZE, 0]

    def change_direction(self, new_dir):
        # Запрещаем разворот на 180 градусов
        if new_dir != [-self.direction[0], -self.direction[1]]:
            self.direction = new_dir

    def move(self, grow=False):
        # Вычисляем новые координаты головы
        new_head = [
            self.body[0][0] + self.direction[0],
            self.body[0][1] + self.direction[1]
        ]

        # Добавляем новую голову
        self.body.insert(0, new_head)

        # Если змейка не съела еду, удаляем хвост
        if not grow:
            self.body.pop()

    def check_collision(self, width, height):
        head = self.body[0]

        # Проверяем столкновение с границами экрана
        if (head[0] < 0 or head[0] >= width or
                head[1] < 0 or head[1] >= height):
            return True

        # Проверяем столкновение с собственным телом
        if head in self.body[1:]:
            return True

        return False

    def draw(self, screen):
        # Отрисовываем все сегменты змейки
        for segment in self.body:
            pygame.draw.rect(
                screen,
                (0, 255, 0),
                pygame.Rect(
                    segment[0],
                    segment[1],
                    CELL_SIZE,
                    CELL_SIZE
                )
            )