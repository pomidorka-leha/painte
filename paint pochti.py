import pygame

pygame.init()

# Настройки окна
screen_width = 1000
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("почти паинт")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
brovn= (150, 75, 0)
YELLOW = (255, 255, 0)

# Переменные для рисования
drawing = False
last_pos = None
current_color = BLACK
brush_size = 5

#лайны


# Основной цикл программы
running = True
while running:
    r1= image = pygame.image.load('house-coloring-page-simple-country-farm-home-free-outline-sketch_529288_wh860.png').convert_alpha()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Левая кнопка мыши
                drawing = True
                last_pos = event.pos
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                drawing = False
                last_pos = None
        elif event.type == pygame.MOUSEMOTION:
            if drawing and last_pos:
                new_pos = event.pos
                pygame.draw.line(screen, current_color, last_pos, new_pos, brush_size)
                last_pos = new_pos
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                current_color = RED
            elif event.key == pygame.K_g:
                current_color = GREEN
            elif event.key == pygame.K_b:
                current_color = BLUE
            elif event.key == pygame.K_f:
                current_color = BLACK
            elif event.key == pygame.K_l:
                current_color = WHITE
            elif event.key == pygame.K_d:
                current_color = brovn
            elif event.key == pygame.K_y:
                current_color = YELLOW     
            elif event.key == pygame.K_c:
                screen.fill(WHITE)  # Очистка экрана цветом фона (белый)
            elif event.key == pygame.K_v:
                screen.blit(r1, (0,0))       
            elif event.key == pygame.K_UP:
                brush_size += 2
            elif event.key == pygame.K_DOWN:
                if brush_size > 2:
                    brush_size -= 2


    # Обновление экрана
    pygame.display.flip()

pygame.quit()
