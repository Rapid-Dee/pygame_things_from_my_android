import numpy as np
import pygame as pg
from math import *
import random as rnd
PI2 = 3.141592*2/3
W = 128
H = 2*W

pg.init()
screen = pg.display.set_mode((W,H),pg.FULLSCREEN | pg.SCALED,16)
pg.display.set_caption("Hello World")

FPS = 60
clock = pg.time.Clock()


tileset = pg.image.load("TileSet.png").convert_alpha()
box = pg.Rect(0,0,16,16)

tree = pg.Surface(box.size,pg.SRCALPHA)
tree.blit(tileset,(0,0))
bush = pg.Surface(box.size,pg.SRCALPHA)
bush.blit(tileset,(-16,0))
lake = pg.Surface(box.size,pg.SRCALPHA)
lake.blit(tileset,(0,-16))
rock = pg.Surface(box.size,pg.SRCALPHA)
rock.blit(tileset,(-16,-16))

tiles = (tree,bush,lake,rock)

tilemap = pg.Surface((W,H),pg.SRCALPHA)


for i in range(0,W,16):
    for j in range(0,H,16):
        tilemap.blit(tiles[rnd.randint(0,3)],(i,j))

tilemap2 = tilemap.copy()
tilemap2.fill((255,255,255,64),special_flags=pg.BLEND_RGBA_SUB)

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    t = pg.time.get_ticks()

    screen.fill((127+sin(t/1000-PI2)*127,127+sin(t/1000)*127,127+sin(t/1000+PI2)*127))
    screen.blit(tilemap2,(sin(t/500)*8,sin(t/100)*8))
    screen.blit(tilemap,(sin(t/500)*10,sin(t/100)*10))

    pg.display.update()
    clock.tick(FPS)