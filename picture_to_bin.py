import pygame as pg
import numpy as np
from math import *
screen = pg.display.set_mode((16,16),pg.SCALED|pg.FULLSCREEN,1)

file = open("binary2.txt","w")
FPS = 60
clock = pg.time.Clock()

def c2b(c):
    rb = bin(floor(c[0]/32))[2:]
    gb = bin(floor(c[1]/32))[2:]
    bb = bin(floor(c[2]/64))[2:]
    rn = (3-len(rb))*"0"+rb
    gn = (3-len(gb))*"0"+gb
    bn = (2-len(bb))*"0"+bb
    bn = rn+gn+bn
    return bn

img = pg.image.load("img.jpg")
img2 = img.copy()
colors = []
pixarr = pg.PixelArray(img)
for y in range(8):
    for x in range(8):
        n = tuple(img.get_at((x,y)))
        n = ((n[0]+1)//32*32,(n[1]+1)//32*32,(n[2]+1)//64*64)
        file.write(str(n))
        colors.append(n)

colors = list(map(c2b,colors))
colors = " ".join(colors)

file.write("\n")
file.write(colors)
file.close()

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
    screen.blit(img2,(0,0))
    pg.display.update()
    clock.tick(FPS)