import pygame as pg
from math import *
W=256
H=W*2

hp = 0

pg.init()
scr = pg.display.set_mode((W,H),pg.FULLSCREEN|pg.SCALED)

FPS=60
clock = pg.time.Clock()

class Bar:
    def __init__(self,scr,pos,max=5):
        self.scr = scr
        self.pos = pos
        self.max =max

    def draw(self,data):
        pg.draw.rect(self.scr,(255,255,255),(self.pos[0]-2,self.pos[1]-2,4*self.max+4,8+4))
        pg.draw.rect(self.scr,(64,64,64),(self.pos[0],self.pos[1],4*self.max,8))
        for i in range(int(data)):
            sp = 0 if i<=self.max-8 else i-self.max+8
            r = min(sp**3*32,255)
            g = max(255-sp*16,0)
            b=0
            pg.draw.rect(self.scr,(r,g,b),(self.pos[0]+i*4,self.pos[1],4,8))

bars = list(Bar(scr,(4,y*16+8),max=20) for y in range(0,32))
bars2 = list(Bar(scr,(68,y*16+8),max=20) for y in range(0,32))
bars3 = list(Bar(scr,(132,y*16+8),max=20) for y in range(0,32))


bg = pg.Surface((W,H))
bg.fill(pg.Color("black"))
for i in range(0,W,16):
    pg.draw.line(bg,(64,64,64),(i,0),(i,H))
for j in range(0,H,16):
    pg.draw.line(bg,(64,64,64),(0,j),(W,j))


while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
    
    scr.blit(bg,(0,0))
    
    for b in range(len(bars)):
        
        bars3[b].draw(abs(sin(hp+b)*20))
        bars2[b].draw(abs(cos(hp+b/2)*25))
        bars[b].draw(abs(sin(hp+b/4)*30))
    
    hp+=0.03
    
    pg.display.update()
    clock.tick(FPS)