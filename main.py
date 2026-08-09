from math import sqrt
import time
import pygame

pygame.init()
screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption("Agar.io")

bg_color = (230, 230, 230)
up = False
down = False
right = False
left = False
sum_score = 0  # Переименовал sum, так как sum() - это встроенная функция Python

# ВАЖНО: убедитесь, что файл 'fon.jpg' лежит в той же папке, что и этот скрипт!
try:
    bg = pygame.image.load('fon.jpg')
except pygame.error:
    # Если картинки нет, создадим пустую поверхность, чтобы код не падал
    bg = pygame.Surface((700, 700))
    bg.fill(bg_color)

cx = [600, 800, 300, 500, 120, 720, 100, 250, 700, 450]
cy = [600, 800, 300, 200, 700, 100, 50, 800, 200, 90]

my_font = pygame.font.SysFont(None, 35)
my_font_1 = pygame.font.SysFont(None, 100)
diametr = 25

colors = [
    [255, 0, 0], [0, 255, 0], [255, 0, 0], [255, 0, 0], [0, 0, 255],
    [0, 255, 0], [0, 255, 0], [0, 0, 255], [0, 0, 255], [255, 0, 0]
]
diametrs = [20, 30, 50, 30, 60, 45, 20, 70, 55, 90]

clock = pygame.time.Clock()

y_line = -400
is_game_running = True

while is_game_running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            is_game_running = False

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_w: up = True
            if e.key == pygame.K_s: down = True
            if e.key == pygame.K_d: right = True
            if e.key == pygame.K_a: left = True
        if e.type == pygame.KEYUP:
            if e.key == pygame.K_w: up = False
            if e.key == pygame.K_s: down = False
            if e.key == pygame.K_d: right = False
            if e.key == pygame.K_a: left = False

    # Движение
    if up and y_line < 250:
        for i in range(len(cy)):
            cy[i] += 5
        y_line += 5
    if down:
        for i in range(len(cy)):
            cy[i] -= 5
        y_line -= 5
    if right:
        for i in range(len(cx)):
            cx[i] -= 5
    if left:
        for i in range(len(cx)):
            cx[i] += 5

    # Проверка столкновений (ОБЕДЕНЕНО В ОДИН ЦИКЛ С ПРАВИЛЬНЫМИ ОТСТУПАМИ)
    for i in range(len(cx)):
        dist = sqrt((cx[i] - 390) ** 2 + (cy[i] - 350) ** 2)  # Центр игрока у вас (390, 350) в отрисовке

        if dist <= diametr + diametrs[i]:
            if diametr > diametrs[i]:
                cx[i] = -100000000
                cy[i] = -100000000
                diametr += diametrs[i] // 4
                sum_score += 1
            elif diametr < diametrs[i]:
                print("Вы проиграли! Вас съели.")
                is_game_running = False
                break

    if sum_score == 10:
        screen.fill(bg_color)
        text2 = my_font_1.render('Вы победили!', False, (255, 0, 0))
        screen.blit(text2, (130, 300))
        pygame.display.update()
        time.sleep(5)
        is_game_running = False

    # Отрисовка
    screen.fill(bg_color)
    screen.blit(bg, (0, 0))

    pygame.draw.line(screen, (0, 0, 0), [-10000, y_line], [10000, y_line], 3)

    text1 = my_font.render(f'Ваш размер: {diametr} ', False, (255, 255, 255))
    screen.blit(text1, (50, 620))

    # Рисуем еду
    for i in range(len(cx)):
        if cx[i] > -10000:  # Рисуем только живые бактерии
            pygame.draw.circle(screen, colors[i], [cx[i], cy[i]], diametrs[i])

    # Рисуем игрока (в координатах 390, 350, как у вас в коде в конце)
    pygame.draw.circle(screen, (255, 255, 255), (390, 350), diametr)

    pygame.display.update()
    clock.tick(30)

pygame.quit()
