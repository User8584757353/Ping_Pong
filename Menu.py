import pygame
from pygame import sprite, transform, image, font, key, K_UP, K_DOWN, K_w, K_s, display, time


# Класс Sprite-подобный родительский класс
class GameSprite(sprite.Sprite):
    def __init__(self, image_path, x, y, speed, width, height):
        super().__init__()
        # Загружаем и масштабируем изображение
        self.image = transform.scale(image.load(image_path), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def reset(self, window):
        window.blit(self.image, (self.rect.x, self.rect.y))


# Подкласс для управляемого игрока
class Player(GameSprite):
    def update_r(self, keys):
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < window.get_height() - self.rect.height:
            self.rect.y += self.speed

    def update_l(self, keys):
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < window.get_height() - self.rect.height:
            self.rect.y += self.speed


# Основные параметры
back_color = (200, 255, 255)
win_width = 600
win_height = 500

# Создаем окно
window = display.set_mode((win_width, win_height))
display.set_caption("Пинг Понг")
window.fill(back_color)

# Задаем флаги
game = True
finish = False

# Создаем часы для контроля FPS
clock = time.Clock()
FPS = 60

# Создаем спрайты
racket1 = Player('racket.png', 30, 200, 4, 50, 150)  # слева
racket2 = Player('racket.png', 520, 200, 4, 50, 150)  # справа
ball = GameSprite('tenis_ball.png', 200, 200, 4, 50, 50)

# Инициализация шрифта и текста проигрыша
font.init()
font_obj = font.Font(None, 35)
lose1 = font_obj.render('PLAYER 1 LOSE!', True, (188, 0, 0))
lose2 = font_obj.render('PLAYER 2 LOSE!', True, (180, 0, 0))

# Начальная скорость мяча
speed_x = 3
speed_y = 3

while game:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False

    if not finish:
        # Заполняем фон
        window.fill(back_color)

        # Получаем состояние клавиш
        keys = key.get_pressed()

        # Обновляем положение ракеток
        racket1.update_l(keys)
        racket2.update_r(keys)

        # Обновляем позицию мяча
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        # Проверка столкновений с границами
        if ball.rect.y > window.get_height() - ball.rect.height or ball.rect.y < 0:
            speed_y *= -1
        if ball.rect.x < 0:
            # Мяч прошел за левую линию — проигрыш для игрока 1
            window.blit(lose1, (150, 200))
            finish = True
        elif ball.rect.x > window.get_width() - ball.rect.width:
            # Мяч прошел за правую линию — проигрыш для игрока 2
            window.blit(lose2, (150, 200))
            finish = True

        # Проверка столкновений мяча с ракетками
        if sprite.collide_rect(ball, racket1) or sprite.collide_rect(ball, racket2):
            speed_x *= -1  # Меняем направление мяча

        # Отрисовка спрайтов
        racket1.reset(window)
        racket2.reset(window)
        ball.reset(window)

        display.update()
        clock.tick(FPS)

pygame.quit()