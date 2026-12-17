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
        self.routine=5

class Character:
    def __init__(self,pos,later_pos):
        #setup
        self.w=30
        self.img='assets/character.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        mid=pygame.Vector2(550,100)
        self.x=pos%10*(self.w+10)+mid.x
        self.y=(pos-pos%10)/10*(self.w+10)+mid.y
        if later_pos!=pygame.Vector2(-1,-1):
            self.x=later_pos.x
            self.y=later_pos.y
        self.pos=pygame.Vector2(self.x-self.w/2,self.y-self.w/2)
        
        #stable
        self.max_speed=100
        self.speed=self.max_speed
        self.view=60
        self.nerf_ratio=0.7
        self.birth_age=30
        self.birth_cooldown=3
        
        #feel
        self.feel_full_food=5
        self.feel_full_water=4
        self.bad_hungry=1
        self.bad_thirsty=0.5
        self.feel_hungry=3
        self.feel_thirsty=2
        
        #enery cost
        self.normal_food_cost=0.1
        self.normal_water_cost=0.05
        self.ratio_move_cost=1.5
        
        #decision
        self.direction=pygame.Vector2(0,0)
        self.decided=False
        
        #action
        self.eating=False
        self.drinking=False
        
        #state
        self.food=3
        self.water=3
        self.age=0
        
        #setup
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.view_rect=pygame.Rect(self.pos.x+self.w/2-self.view/2,self.pos.y+self.w/2-self.view/2,self.view,self.view)
    def draw(self):
        screen.blit(self.img,self.pos)
        #pygame.draw.rect(screen,(255,0,0),self.rect,1)
        #pygame.draw.rect(screen,(255,0,0),self.view_rect,1)
    def update(self):
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.view_rect=pygame.Rect(self.pos.x+self.w/2-self.view/2,self.pos.y+self.w/2-self.view/2,self.view,self.view)
    def move(self,dt):
        velocity=self.speed*self.direction
        self.pos+=velocity*dt
        self.update()
        

class Water:
    def __init__(self,pos,width,height):
        self.w=width
        self.h=height
        self.img='assets/water.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.h))
        self.pos=pos
        self.center=pos+pygame.Vector2(self.w/2,self.h/2)
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.h)
    def draw(self):
        screen.blit(self.img,self.pos)

class Food:
    def __init__(self,pos):
        self.w=30
        self.img='assets/food.png'
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        self.pos=pos
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
    def draw(self):
        screen.blit(self.img,self.pos)