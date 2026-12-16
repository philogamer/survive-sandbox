import pygame
import random
import math
from information import *
pygame.init()
pygame.mixer.init()
pygame.font.init()
font=pygame.font.Font('font.ttf',50)

def write(text,font,color,position,screen):
    screen.blit(font.render(text,True,color),position)

def draw(msto):
    screen.fill((0,0,0))
    for i in msto.waters:
        i.draw()
    for i in msto.foods:
        i.draw()
    for i in msto.characters:
        i.draw()

def born_first(msto,number):
    gacha=list(range(0,30))
    a=0
    while a<number:
        pos=random.choice(gacha)
        msto.characters.append(Character(pos))
        gacha.remove(pos)
        a+=1
def born_water(msto,size):
    gacha_y=list(range(0,700-60))
    gacha_x=list(range(0,1400-60))
    a=0
    while a<size:
        width=random.randint(60,200)
        heigth=random.randint(60,200)
        x=random.choice(gacha_x)
        y=random.choice(gacha_y)
        if x+width>1400:
            x=1400-width
        if y+heigth>700:
            y=700-heigth
        pos=pygame.Vector2(x,y)
        msto.waters.append(Water(pos,width,heigth))
        for i in range(x-5,x+width+5+1):
            if i in gacha_x: gacha_x.remove(i)
        for i in range(y-5,y+width+5+1):
            if i in gacha_y: gacha_y.remove(i)

        a+=width*heigth
def born_food(msto,number):
    a=0
    while a<number:
        pos=pygame.Vector2(random.randint(0,1400),random.randint(0,700))
        msto.foods.append(Food(pos))
        a+=1

def life(msto,dt):
    for i in msto.characters:
        hungry(msto,i,dt)
        if i.food<=0:
            msto.characters.remove(i)
def hungry(msto,character,dt):
    cha=character
    cha.food-=cha.normal_food_cost*dt
    if cha.food<cha.feel_full_food:
        if cha.food<cha.feel_hungry or cha.eating:
            if cha.food<cha.bad_hungry:
                cha.speed=cha.max_speed*(1-cha.nerf_ratio)
            else:
                cha.speed=cha.max_speed
            find_and_eat(msto,cha,dt)
            cha.eating=True
        else:
            cha.speed=cha.max_speed
    if cha.food>=cha.feel_full_food:
        cha.eating=False
def find_and_eat(msto,cha,dt):
    eat=False
    target=pygame.Vector2(-10,-10)
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0):
        a=pygame.Vector2(random.uniform(-1,1),random.uniform(-1,1))
        cha.direction=pygame.math.Vector2.normalize(a)
    for i in msto.foods:
        if i.rect.colliderect(cha.rect):
            eat=True
            cha.food+=1
            msto.foods.remove(i)
            break
        if i.rect.colliderect(cha.view_rect):
            target=i.pos
    if eat:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    if not eat:
        cha.food-=dt*cha.normal_food_cost*cha.ratio_move_cost
    cha.move(dt)

