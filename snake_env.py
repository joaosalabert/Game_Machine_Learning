import pygame as pg
from random import randint

WIDTH, HEIGHT, SIZE = 600, 600, 20

class SnakeEnv:
    def __init__(self):
        pg.init()
        self.frame = pg.display.set_mode((WIDTH, HEIGHT)) 
        self.clock = pg.time.Clock()
        self.reset()

    def reset(self):
        self.running = True
        self.spaces = ((WIDTH//SIZE))-1
        self.x, self.y = randint(0, self.spaces)*SIZE, randint(0, self.spaces)*SIZE
        self.dx, self.dy = SIZE, 0
        self.fx, self.fy = randint(0, self.spaces)*SIZE, randint(0, self.spaces)*SIZE
        self.body = [[self.x, self.y]]
        while [self.fx, self.fy] in self.body:
            self.fx, self.fy = randint(0, self.spaces)*SIZE, randint(0, self.spaces)*SIZE

    def step(self, action):
        #Add a reward for the AI know it is going well or not:
        reward = 0
        if action == 0:
            pass
        elif action == 1:
            self.dx, self.dy = self.dy, -self.dx
        elif action == 2:
            self.dx, self.dy = -self.dy, self.dx
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
        self.x += self.dx
        self.y += self.dy
        if (self.x > 580) or (self.x < 0) or (self.y > 580) or (self.y < 0):
            reward = -1
            self.running = False
        self.body.insert(0, [self.x, self.y])
        if (self.fx == self.x) and (self.fy == self.y):
            reward = 1
            self.fx, self.fy = randint(0, self.spaces)*SIZE, randint(0, self.spaces)*SIZE
            while ([self.fx, self.fy] in self.body):
                self.fx, self.fy = randint(0, self.spaces)*SIZE, randint(0, self.spaces)*SIZE
        else:
            self.body.pop()
        if self.body.count([self.x, self.y]) == 2:
            reward = -1
            self.running = False
        return self.running, reward

    def render(self):
        self.frame.fill((0, 0, 0))
        for bx, by in self.body:
            pg.draw.rect(self.frame, (0, 200, 0), (bx, by, SIZE, SIZE))
        pg.draw.rect(self.frame, (200, 0, 0), (self.fx, self.fy, SIZE, SIZE))
        pg.display.flip()
        self.clock.tick(5)

    def is_danger(self, x, y):
        return ((x > 580) or (y > 580)) or ((x < 0) or (y < 0)) or ([x, y] in self.body)
    
    def get_state(self):
        #Check if there's body or wall in every direction:
        sx, sy = (self.x + self.dx), (self.y + self.dy)
        danger_straight = self.is_danger(sx, sy)
        lx, ly = (self.x + self.dy), (self.y - self.dx)
        danger_left = self.is_danger(lx, ly)
        rx, ry = (self.x - self.dy), (self.y + self.dx)
        danger_right = self.is_danger(rx, ry)
        #Check what direction the snake is going:
        going_up = self.dy < 0
        going_down = self.dy > 0
        going_left = self.dx < 0
        going_right = self.dx > 0
        #Check what direction the snake needs to go to eat the food:
        food_up = self.y > self.fy
        food_down = self.y < self.fy
        food_left = self.x > self.fx
        food_right = self.x < self.fx

        return danger_left, danger_right, danger_straight, going_down, going_up, going_left, going_right, food_down, food_up, food_left, food_right