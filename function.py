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
        for i in range(x,x+width+1):
            if i in gacha_x: gacha_x.remove(i)
        for i in range(y,y+width+1):
            if i in gacha_y: gacha_y.remove(i)

        a+=width*heigth

def born_food(msto,number):
    a=0
    while a<number:
        pos=pygame.Vector2(random.randint(0,1400),random.randint(0,700))
        msto.foods.append(Food(pos))
        a+=1