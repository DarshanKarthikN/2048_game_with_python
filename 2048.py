import pygame as pyg
import numpy as np
pyg.init()

window_width = 600
window_length = 600
screen = pyg.display.set_mode((window_width, window_length))
pyg.display.set_caption("2048")
clock = pyg.time.Clock()
font = pyg.font.SysFont(None, 32)

def new_block():
    np.random.choice([2,4], p=[0.75, 0.25])
    return
    
def fill(n):
    x = (200, 200, 200)
    return x

def lay_blocks():
    x_start = 70
    y_start = 95
    for i in range(4):
        for j in range(4):
            pyg.draw.rect(screen, fill(1), (x_start, y_start, 110, 110), border_radius = 10)
            y_start += 120
        x_start += 120
        y_start = 95
    return

running = True
while running:
    screen.fill((0, 0, 0))
    pyg.draw.rect(screen, (255, 255, 255), (5,5,150,40))
    pyg.draw.rect(screen, (255, 105, 180), (50,75,510,510), width = 10, border_radius = 36)
    lay_blocks()
    pyg.display.flip()
    clock.tick(60)
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False
        if event.type == pyg.KEYDOWN and event.key == pyg.K_r:
            print('game restarted')

pyg.quit()