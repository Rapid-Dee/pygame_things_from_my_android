import pygame as pg
import sys
pg.init()
screen = pg.display.set_mode((136, 240),pg.FULLSCREEN | pg.SCALED)
pg.display.set_caption("Hello World")

EXIT = False
W = 16
H = 16

animate = False
gravity = 0


FPS = 60
clock = pg.time.Clock()

bg_tex = pg.image.load("bg.png").convert()
bg_rect = bg_tex.get_rect()

text = pg.font.Font("font.ttf",32)

fg = pg.Surface(bg_rect.size,pg.SRCALPHA)


eye_tex = pg.image.load("eyeball.png")
eye_tex = pg.transform.scale(eye_tex,(64,64))
rot_tex = eye_tex

eye_rect = eye_tex.get_rect()
eye_rect.center = 68,60
rot_rect = rot_tex.get_rect()


blend = pg.Surface((136,240),pg.SRCALPHA,32)
blend.fill(pg.Color(255,255,255,0))

btn_tex = pg.image.load("start.png")
btn_tex = pg.transform.scale(btn_tex,(128,64))
btn_rect = btn_tex.get_rect()
btn_rect.center = 68,180

img = pg.image.load('co.png')
img = pg.transform.scale(img,(W,H))
rect = img.get_rect()

color = pg.Color(255,0,0)
white = pg.Color(255,255,255)

def post(n):
    return (((n//8))*8)

# ==== MENU ====
while True:
    
    if EXIT:
        break
    
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.MOUSEBUTTONDOWN:
            pos=pg.mouse.get_pos()
            if btn_rect.collidepoint(pos):
                animate = True
    
        
    #rect.center = pos[0],pos[1]

    #pg.time.get_ticks()
    #screen.fill(white)
    
    fg.fill((0,0,0,0))
    screen.blit(bg_tex,(0,0))
    #pg.draw.rect(screen, color,rect)
    #screen.blit(img,rect)
    
    
    fg.blit(rot_tex,(eye_rect.center[0]-rot_rect.center[0],eye_rect.center[1]-rot_rect.center[1]))
    fg.blit(btn_tex,btn_rect)
    txt = text.render("EYEBALL",False,(255,255,255))
    fg.blit(txt,(0,120))
    screen.blit(fg,(0,0))
    
    
    
    if animate:
        btn_rect.center = btn_rect.center[0] - gravity*2+2, btn_rect.center[1]
        rot_tex = pg.transform.rotate(eye_tex,-gravity**3-gravity)
        rot_rect = rot_tex.get_rect()
        eye_rect.center = eye_rect.center[0], eye_rect.center[1] + gravity*2-3
        gravity += 0.1
        fg.set_alpha(max(0,post(255-gravity*42)))
        blend.fill((255,255,255,max(0,post(255-gravity*64))))
        screen.blit(blend,(0,0))
    if gravity>10:
        EXIT = True
    
    pg.display.update()
    clock.tick(FPS)

EXIT = False
gravity = -4
eye_tex = pg.transform.scale(eye_tex,(32,32))
eye_rect = eye_tex.get_rect()
eye_rect.center = (68,200)


while True:
    if EXIT:
        break
        
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.MOUSEBUTTONDOWN:
            gravity = -2
    
    
    if gravity < 3:
        gravity += 0.1
    if eye_rect.center[1]>240:
        EXIT = True
    
    rot_tex = pg.transform.rotate(eye_tex,-gravity*30)
    rot_rect = rot_tex.get_rect()
    eye_rect.center = eye_rect.center[0], eye_rect.center[1] + gravity*2
    
    screen.blit(bg_tex,(0,0))
    screen.blit(rot_tex,(eye_rect.center[0]-rot_rect.center[0],eye_rect.center[1]-rot_rect.center[1]))
    
    
    
    pg.display.update()
    clock.tick(FPS)

fg = pg.Surface(bg_rect.size,pg.SRCALPHA)
fg.set_alpha(0)
gravity = 0
EXIT = False
while True:
    if EXIT:
        break
        
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.MOUSEBUTTONDOWN:
            EXIT = True
    
    if gravity<256:
        gravity+=1
    
    fg.set_alpha(gravity)
    
    screen.blit(bg_tex,(0,0))
    #screen.blit(rot_tex,(eye_rect.center[0]-rot_rect.center[0],eye_rect.center[1]-rot_rect.center[1]))
    
    txt2 = text.render("GAME",False,(255,0,0))
    fg.blit(txt2,(0,0))
    txt2 = text.render("OVER",False,(255,0,0))
    fg.blit(txt2,(0,32))
    screen.blit(fg,(0,0))
    
    pg.display.update()
    clock.tick(FPS)

pg.quit()
#sys.exit()