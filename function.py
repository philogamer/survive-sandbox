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
        i.age+=dt
        i.water-=i.normal_water_cost*dt
        i.food-=i.normal_food_cost*dt
        if i.birth_cooldown<3: i.birth_cooldown+=dt
        if i.age>=i.birth_age and i.water>i.feel_thirsty and i.food>i.feel_hungry:
            if i.birth_cooldown>=3: birth(msto,i,dt)
        elif (not i.eating and i.food>i.feel_hungry) or (i.water<i.feel_thirsty and i.food>i.feel_hungry):
            thirsty(msto,i,dt)
        else:
            hungry(msto,i,dt)
        if i.food<=0 or i.water<=0:
            msto.characters.remove(i)
def hungry(msto,character,dt):
    cha=character
    if cha.food<cha.feel_full_food:
        if cha.food<cha.feel_hungry or cha.eating:
            if not cha.eating: cha.direction=pygame.Vector2(0,0)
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
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        cha.direction=pygame.math.Vector2.normalize(loot)
    for i in msto.foods:
        if i.rect.colliderect(cha.rect):
            eat=True
            cha.food+=1
            msto.foods.remove(i)
            break
        if i.rect.colliderect(cha.view_rect):
            target=i.pos
            break
    if eat:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    if not eat:
        cha.food-=dt*cha.normal_food_cost*cha.ratio_move_cost
        cha.water-=dt*cha.normal_water_cost*cha.ratio_move_cost
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)

def thirsty(msto,character,dt):
    cha=character
    if cha.water<cha.feel_full_water:
        if cha.water<cha.feel_thirsty or cha.drinking:
            if not cha.drinking: cha.direction=pygame.Vector2(0,0)
            if cha.water<cha.bad_thirsty:
                cha.speed=cha.max_speed*(1-cha.nerf_ratio)
            else:
                cha.speed=cha.max_speed
            find_and_drink(msto,cha,dt)
            cha.drinking=True
        else:
            cha.speed=cha.max_speed
    if cha.water>=cha.feel_full_water:
        cha.drinking=False
def find_and_drink(msto,cha,dt):
    drink=False
    target=pygame.Vector2(-10,-10)
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0):
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        cha.direction=pygame.math.Vector2.normalize(loot)
    for i in msto.waters:
        if i.rect.colliderect(cha.rect):
            drink=True
            cha.water+=1
            cha.decided=False
            break
        if i.rect.colliderect(cha.view_rect) and not cha.decided:
            check=cha.pos+pygame.Vector2(cha.w/2,cha.w/2)
            direction=i.center-check
            if abs(direction.x)<=cha.speed*dt:
                cha.decided=True
                cha.direction=pygame.Vector2(0,direction.y)
            elif abs(direction.y)<=cha.speed*dt:
                cha.decided=True
                cha.direction=pygame.Vector2(direction.x,0)
            else:
                x=pygame.Vector2(cha.pos)
                y=pygame.Vector2(cha.pos)
                z=pygame.Vector2(cha.pos)
                while True:
                    if direction.x>0: x+=pygame.Vector2(1,0)*cha.speed*dt
                    else: x-=pygame.Vector2(1,0)*cha.speed*dt
                    if i.rect.colliderect(pygame.Rect(pygame.Rect(x.x,x.y,cha.w,cha.w))):
                        cha.decided=True
                        cha.direction=pygame.Vector2(direction.x,0)
                        
                        break
                    if direction.y>0: y+=pygame.Vector2(0,1)*cha.speed*dt
                    else: y-=pygame.Vector2(0,1)*cha.speed*dt
                    if i.rect.colliderect(pygame.Rect(pygame.Rect(y.x,y.y,cha.w,cha.w))):
                        cha.decided=True
                        cha.direction=pygame.Vector2(0,direction.y)
                        break
                    z+=pygame.math.Vector2.normalize(direction)*cha.speed*dt
                    if i.rect.colliderect(pygame.Rect(pygame.Rect(z.x,z.y,cha.w,cha.w))):
                        cha.decided=True
                        cha.direction=pygame.Vector2(direction)
                        break
    if drink:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    if not drink:
        cha.water-=dt*cha.normal_water_cost*cha.ratio_move_cost
        cha.food-=dt*cha.normal_food_cost*cha.ratio_move_cost
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)

def birth(msto,cha,dt):
    target=pygame.Vector2(-10,-10)
    birth=False
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0):
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        cha.direction=pygame.math.Vector2.normalize(loot)
    for i in msto.characters:
        if i!=cha and i.birth_cooldown>=3:
            if i.rect.colliderect(cha.rect):
                birth=True
                msto.characters.append(Character((i.pos+cha.pos)*0.5))
                cha.birth_cooldown=0
                i.birth_cooldown=0
                break
            if i.rect.colliderect(cha.view_rect):
                target=i.pos
                break
    if birth:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    if not birth:
        cha.food-=dt*cha.normal_food_cost*cha.ratio_move_cost
        cha.water-=dt*cha.normal_water_cost*cha.ratio_move_cost
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)

    
    