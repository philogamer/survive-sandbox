import pygame
import random
import math
import function as fun

pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1400,700))
transparentscreen=pygame.Surface((1400,700), pygame.SRCALPHA)
pygame.display.set_caption('survive test')
clock=pygame.time.Clock()

running=True

csto=fun.Constore()
msto=fun.Mapstore()


while running:
    dt=clock.tick(60)/1000*3
    mouse_pos=pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        if event.type==pygame.MOUSEWHEEL and msto.setting_on:
            a=0
            for i in msto.graph_buttons:
                i.pos.y+=10*event.y
                if i.pos.y<-300+a*40:
                    i.pos.y=-300+a*40
                if i.pos.y>10+a*40:
                    i.pos.y=10+a*40
                a+=1
    msto.routine+=dt
    if csto.new:
        msto=fun.Mapstore()
        fun.set_up(msto)
        fun.born_first(msto,30)
        fun.born_water(msto,1400*700*msto.en.waters_in_area)
        csto.new=False
    if msto.routine>=2:
        if len(msto.foods)<200:fun.born_food(msto,15)
        msto.routine=0
        fun.take_average(msto)
    fun.button(msto,mouse_pos)
    fun.environment(msto,dt)
    fun.life(msto,dt)
    if len(msto.characters)<=0:
        csto.new=True
    else:
        fun.draw(msto)
    
    
    
    
    pygame.display.update()
    
    

pygame.quit()