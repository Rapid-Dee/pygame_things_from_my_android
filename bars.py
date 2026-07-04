import pygame as pg
from math import sin
W=128
H=W*2

hp = 0

pg.init()
scr = pg.display.set_mode((W,H),pg.FULLSCREEN|pg.SCALED)

FPS=60
clock = pg.time.Clock()

class Bar:
    def __init__(self,scr,pos):
        self.scr = scr
        self.pos = pos

    def draw(self,data):
        pg.draw.rect(self.scr,(64,64,64),(self.pos[0]+2,self.pos[1]+2,76,8))
        for i in range(int(data)%20):
            pg.draw.rect(self.scr,(255*(i)/20,255*(20-i)/20,0),(self.pos[0]+i*4,self.pos[1],4,8))

bar = Bar(scr,(0,0))
bar2 = Bar(scr,(0,16))
bar3 = Bar(scr,(0,32))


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
    bar.draw(5)
    bar2.draw(-hp*3)
    bar3.draw(10+sin(hp/2)*10)
    
    hp+=0.1
    
    pg.display.update()
    clock.tick(FPS)