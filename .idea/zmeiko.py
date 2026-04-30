import pygame
import random
import sys


pygame.init()

# Настройки окна
WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")

# Цвета и размеры
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CELL_SIZE = 40

# Класс для сегмента змейки
class Segment:
    def __init__(self, xpos, ypos):
        self.x = xpos
        self.y = ypos

    def draw(self, surface):
        pygame.draw.rect(surface, WHITE, (self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE))

# Класс для игры
class SnakeGame:
    def __init__(self):
        self.snake = [Segment(5, 5)]
        self.direction = (0, -1)  # Начальное направление вверх
        self.apple = self.spawn_apple()
        self.running = True
        self.clock = pygame.time.Clock()

    def spawn_apple(self):
        while True:
            x, y = random.randint(0, WIDTH // CELL_SIZE - 1), random.randint(0, HEIGHT // CELL_SIZE - 1)
            if all(segment.x != x or segment.y != y for segment in self.snake):
                return Segment(x, y)

    def change_direction(self, new_direction):
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:  # Запрет на движение назад
            self.direction = new_direction

    def update(self):
        # Перемещение змейки
        new_head = Segment(self.snake[0].x + self.direction[0], self.snake[0].y + self.direction[1])
        self.snake = [new_head] + self.snake[:-1]

        # Проверка столкновения с яблоком
        if new_head.x == self.apple.x and new_head.y == self.apple.y:
            self.snake.append(Segment(self.snake[-1].x, self.snake[-1].y))
            self.apple = self.spawn_apple()

        # Проверка столкновения с границами
        if new_head.x < 0 or new_head.x >= WIDTH // CELL_SIZE or new_head.y < 0 or new_head.y >= HEIGHT // CELL_SIZE:
            self.running = False  # Конец игры

    def draw(self):
        screen.fill(BLACK)
        self.apple.draw(screen)
        for segment in self.snake:
            segment.draw(screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.change_direction((-1, 0))
                    elif event.key == pygame.K_RIGHT:
                        self.change_direction((1, 0))
                    elif event.key == pygame.K_UP:
                        self.change_direction((0, -1))
                    elif event.key == pygame.K_DOWN:
                        self.change_direction((0, 1))

            self.update()
            self.draw()
            self.clock.tick(5)  # Скорость игры

# Запуск игры
game = SnakeGame()
game.run()