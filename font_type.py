import pygame as pg

pg.init()
screen = pg.display.set_mode((256,256),pg.FULLSCREEN | pg.SCALED,16)
pg.display.set_caption("Hello World")

FPS = 60
clock = pg.time.Clock()

f1 = pg.font.Font("Fonts/Geo-Regular.ttf",32)
f2 = pg.font.Font("Fonts/BlackOpsOne-Regular.ttf",32)
f3 = pg.font.Font("Fonts/DarumadropOne-Regular.ttf",32)
f4 = pg.font.Font("Fonts/Jacquard12-Regular.ttf",32)
f5 = pg.font.Font("Fonts/Silkscreen-Regular.ttf",32)

#Silkscreen-Regular
while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    t = pg.time.get_ticks()
    
    text = f1.render("oh no!",False,(255,0,255))
    screen.blit(text,(0,0))
    text = f2.render("This is a font",False,(0,255,255))
    screen.blit(text,(0,32))
    text = f3.render("demo. Enjoy,",False,(255,255,0))
    screen.blit(text,(0,64))
    text = f4.render("Good luck!",False,(0,255,0))
    screen.blit(text,(0,96))
    text = f5.render("Farewel...",False,(255,0,0))
    screen.blit(text,(0,128))
    
    
    
    pg.display.update()
    clock.tick(FPS)