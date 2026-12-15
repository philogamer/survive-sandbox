import pygame
import random
import math
pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1400,700))
transparentscreen=pygame.Surface((1400,700), pygame.SRCALPHA)
settingscreen=pygame.Surface((1400,700), pygame.SRCALPHA)

class Constore:
    def __init__(self):
        self.new=True        
class Mapstore:
    def __init__(self):
        self.characters=[]
        self.waters=[]
        self.foods=[]


class Character:
    def __init__(self,pos):
        self.w=30
        self.img='assets/character.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        mid=pygame.Vector2(550,100)
        self.pos=pygame.Vector2(pos%10,(pos-pos%10)/10)*(self.w+10)+mid
        self.age=0
        self.hunger=0
        self.thirsty=0
    def draw(self):
        screen.blit(self.img,self.pos)

class Water:
    def __init__(self,pos,width,height):
        self.w=width
        self.h=height
        self.img='assets/water.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.h))
        self.pos=pos
    def draw(self):
        screen.blit(self.img,self.pos)

class Food:
    def __init__(self,pos):
        self.w=30
        self.h=30
        self.img='assets/food.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.h))
        self.pos=pos
    def draw(self):
        screen.blit(self.img,self.pos)