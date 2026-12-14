import pygame as pg
from random import randint

#Defines the values for the frame:
WIDTH, HEIGHT, SIZE = 600, 600, 20
pg.init()
frame = pg.display.set_mode((WIDTH, HEIGHT)) 
clock = pg.time.Clock()

#Variable to easier control when the game stops:
running = True
#Last grid index:
spaces = ((WIDTH//SIZE))-1
#Variables for head coordinates:
x, y = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
#Variables for the directions:
dx, dy = SIZE, 0
#Variables for food coordinates:
fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
#This list will keep all the body parts coordinates:
body = [[x, y]]
#Avoids that the food appears at the same space as the head by randomly picking it positions again until it's different:
while (fx == x) and (fy == y):
    fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
while running:
    #Reads the keyboard pressed:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        #A if for each direction keyboard and avoiding a turn-around:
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
    #Calculate the new head coordinates based on the directions:
    x += dx
    y += dy
    #Stops the game if the head hits the border:
    if (x > 580) or (x < 0) or (y > 580) or (y < 0):
        running = False
    #The head changes position by creating a new block at the next space:
    body.insert(0, [x, y])
    #If the snake eats the food, it randomly picks a new space:
    if (fx == x) and (fy == y):
        fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
        #And also compares with all the body coordinates to avoid the food appears at the wrong place:
        while ([fx, fy] in body):
            fx, fy = randint(0, spaces)*SIZE, randint(0, spaces)*SIZE
    #But, if the snake doesn't eat the food, it removes the last part of the body and make it looks like the snake is walking:
    else:
        body.pop()
    #If the same coordinate appears 2 times, it means the head collided the body, and the game stops:
    if body.count([x, y]) == 2:
        running = False
    frame.fill((0, 0, 0))
    #Draw each part of the body:
    for bx, by in body:
        pg.draw.rect(frame, (0, 200, 0), (bx, by, SIZE, SIZE))
    #Draw the food:
    pg.draw.rect(frame, (200, 0, 0), (fx, fy, SIZE, SIZE))
    pg.display.flip()
    clock.tick(5)

pg.quit()