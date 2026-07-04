import pygame as pg
import numpy as np
screen = pg.display.set_mode((16,16),pg.SCALED|pg.FULLSCREEN)

file = open("binary.txt","r")
FPS = 60
clock = pg.time.Clock()

def b2c(bn):
    r = int("0b"+bn[:3],2)*32
    g = int("0b"+bn[3:6],2)*32
    b = int("0b"+bn[6:8],2)*32*2
    c = (r,g,b)
    return c

colors = file.read().split()
file.close()
while len(colors) < 64:
    colors.append("00000000")
colors = list(map(b2c,colors))
q = " ".join(list(map(str,colors)))
file = open("binary3.txt","w")
file.write(q)
file.close()

pixarr = pg.PixelArray(pg.Surface((8,8)).convert())
for y in range(8):
    for x in range(8):
        pixarr[x,y]=colors[x%8+y*8]
surf = pixarr.make_surface()

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.image.save(surf,"img.jpg")
            pg.quit()
    
    screen.blit(surf,(0,0))
    
    pg.display.update()
    clock.tick(FPS)