import pygame as pg
from math import *

# константы
W,H=128,256

# инициализация экрана (масштабируемый + на весь экран)
pg.init()
screen = pg.display.set_mode((W,H),pg.FULLSCREEN | pg.SCALED)
pg.display.set_caption("Hello World")

# инициализация тиков
FPS = 60
clock = pg.time.Clock()

# предзагрузка текстуры, изм размера
# изначальный размер: 16x16
sucess_img = True
try:
    tex = pg.image.load("car.png").convert_alpha()
    tex = pg.transform.scale(tex,(64,64))
except:
    # если текстуры нету, будет использоваться квадрат
    sucess_img = False
    tex = pg.Surface((64,64))
    tex.fill((255,0,0,255))

# создание прямоугольника размером с экран
rc = pg.Rect(0,0,W,H)


# создание поверхности для эффекта
blend = pg.Surface(rc.size,pg.SRCALPHA,32)

# чтобы измерять (вообще есть clock.get_ticks())
t=0

# основной цикл
while True:
    # условие выхода
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
            
    # измннение t
    t+=0.05
    
    #заливка серым
    screen.fill(pg.Color(128,128,128))
    # заливка слоя для эффектов вычитанием цветов.
    # (255,0,0,255) - (128,128,128,8) = (127,0,0,247)
    # предыдущее изображение на слое не стирается, а становится темнее и прозрачнее
    blend.fill((128,128,128,8),special_flags=pg.BLEND_RGBA_SUB)
    if sucess_img:
        # поворачиваем машинку
        n_t = pg.transform.rotate(tex,45-t*180/3.14159)
        n_r = n_t.get_rect()
        # применяем новую позицию
        pos = (rc.center[0]-n_r.center[0],rc.center[1]-n_r.center[1])
        # двигаем её
        pos = (pos[0] + cos(t)*16,pos[1] + sin(t)*16)
        # рисуем машинку на поверхности для эффектов
        blend.blit(n_t,pos)
    else:
        # без текстуры
        pos = (32+cos(t)*16,96+sin(t)*16)
        blend.blit(tex,pos)

    # рисуем поверхность на экране
    screen.blit(blend,(0,0))
    
    # обновляем экран
    pg.display.update()
    clock.tick(FPS)