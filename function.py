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
    for i in msto.characters:
        i.draw()

def born_first(msto,number):
    gacha=list(range(0,20))
    a=0
    while a<number:
        pos=random.choice(gacha)
        msto.characters.append(Character(pos))
        gacha.remove(pos)
        a+=1