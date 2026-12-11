import pygame as pg
from random import randint

WIDTH, HEIGHT, SIZE = 600, 600, 20
pg.init()

frame = pg.display.set_mode((WIDTH, HEIGHT)) 
clock = pg.time.Clock()
running = True
spaces = ((WIDTH//SIZE))-1
x, y = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
dx, dy = SIZE, 0
fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
points = 0
while (fx == x) and (fy == y):
    fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if (event.key == pg.K_DOWN or event.key == pg.K_s) and dx != 0:
                dy = SIZE
                dx = 0
            elif (event.key == pg.K_UP or event.key == pg.K_w) and dx != 0:
                dy = -SIZE
                dx = 0
            elif (event.key == pg.K_LEFT or event.key == pg.K_a) and dy != 0:
                dx = -SIZE
                dy = 0
            elif (event.key == pg.K_RIGHT or event.key == pg.K_d) and dy != 0:
                dx = SIZE
                dy = 0
    x += dx
    y += dy
    if (x > 580) or (x < 0) or (y > 580) or (y < 0):
        running = False
    if (fx == x) and (fy == y):
        points += 1
        fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
        while (fx == x) and (fy == y):
            fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
    frame.fill((0, 0, 0))
    pg.draw.rect(frame, (0, 200, 0), (x, y, SIZE, SIZE))
    pg.draw.rect(frame, (200, 0, 0), (fx, fy, SIZE, SIZE))
    pg.display.flip()
    clock.tick(5)

pg.quit()