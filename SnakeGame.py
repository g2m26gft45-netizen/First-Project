import pygame as pg
import random

#Creates the window v



BANNER = "Score: "
SCORE = 0 

pg.init()
WIDTH, HEIGHT = 800, 800
screen = pg.display.set_mode((WIDTH, HEIGHT))
speed = 10
clock = pg.time.Clock()

text_font = pg.font.SysFont("Arial",30)

def draw_text(text, font, text_col, x,y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x,y))



move_delay = 0.15
move_timer = 0

CELL_SIZE = 50

ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE



APPLE_SIZE = 50

apple_x = random.randrange(COLS) * CELL_SIZE
apple_y = random.randrange(ROWS) * CELL_SIZE



SNAKE_HEAD = 50
snake_x = random.randrange(COLS) * CELL_SIZE
snake_y = random.randrange(ROWS) * CELL_SIZE

  

system = pg.cursors.Cursor()
pg.mouse.set_cursor(pg.SYSTEM_CURSOR_CROSSHAIR)
player_pos = pg.Vector2(snake_x,snake_y)
direction = pg.Vector2(0,0)

snake = [pg.Vector2(snake_x, snake_y)] 

APPLE = pg.Rect(apple_x,apple_y,APPLE_SIZE,APPLE_SIZE)

running = True
while running:
    dt = clock.tick(60) / 1000 
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type ==pg.KEYDOWN:
            if event.key== pg.K_w: direction = [0,-1]
            elif event.key== pg.K_s: direction = [0,1]
            elif event.key== pg.K_a: direction = [-1,0]
            elif event.key== pg.K_d: direction = [1,0]

        move_delay = 0.1

    move_timer += dt
    if move_timer >= move_delay:
        move_timer = 0


        for i in range(len(snake)-1,0,-1):
            snake[i] = snake[i-1].copy()

        player_pos.x += direction[0] * CELL_SIZE
        player_pos.y += direction[1] * CELL_SIZE

        snake[0] = player_pos.copy()

        if snake[0] in snake[1:]:
             running = False

    if(player_pos.x < 0 or player_pos.x >= WIDTH or
       player_pos.y < 0 or player_pos.y >= HEIGHT):
         running = False








    screen.fill((0, 0, 0))

    draw_text(f"{BANNER}{SCORE}",text_font,(255,255,255), 1, 1)

    

    for x in range(0, WIDTH, CELL_SIZE):
        pg.draw.line(screen,(80,80,80), (x,0),(x,HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
         pg.draw.line(screen,(80,80,80), (0,y),(WIDTH,y))


# Snake positioning
    SNAKE = pg.Rect(player_pos.x,player_pos.y,SNAKE_HEAD,SNAKE_HEAD)
    for segment in snake:
         pg.draw.rect(screen,(75,143,178),
                       (segment.x,segment.y,CELL_SIZE,CELL_SIZE))

# Apple random spawn point

    pg.draw.rect(screen,(244,198,98),APPLE)
    #Snake logic like collisons apple etc...

    if SNAKE.colliderect(APPLE):
         snake.append(player_pos.copy())
         print(snake)
         print(len(snake))

    if SNAKE.colliderect(APPLE):
            SCORE += 1

    if SNAKE.colliderect(APPLE):
        print("Apple eaten!")
        APPLE.x = random.randrange(COLS) * CELL_SIZE
        APPLE.y = random.randrange(ROWS) * CELL_SIZE

    
    pg.display.flip()

pg.quit()

