import pygame as pg, numpy as np
from random import randint

WIDTH, HEIGHT, SIZE = 600, 600, 20
pg.init()

frame = pg.display.set_mode((WIDTH, HEIGHT)) 
clock = pg.time.Clock()
running = True
spaces = ((WIDTH//SIZE))-1
x, y = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
dx, dy = SIZE, 0
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_DOWN or event.key == pg.K_s:
                dy = SIZE
                dx = 0
            elif event.key == pg.K_UP or event.key == pg.K_w:
                dy = -SIZE
                dx = 0
            elif event.key == pg.K_LEFT or event.key == pg.K_a:
                dx = -SIZE
                dy = 0
            elif event.key == pg.K_RIGHT or event.key == pg.K_d:
                dx = SIZE
                dy = 0
    x += dx
    y += dy
    frame.fill((0, 0, 0))
    pg.draw.rect(frame, (0, 200, 0), (x, y, SIZE, SIZE))
    pg.display.flip()
    clock.tick(10)

pg.quit()