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
def draw_graph(msto):
    pass
def take_average(msto,info):
    for i in msto.characters:
        pass

def born_first(msto,number):
    gacha=list(range(0,30))
    a=0
    while a<number:
        pos=random.choice(gacha)
        msto.characters.append(Character(pos,pygame.Vector2(-1,-1)))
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
        i.water-=i.gen_stats['normal_water_cost']*dt
        i.food-=i.gen_stats['normal_food_cost']*dt
        if i.gen_stats['birth_cooldown']<3: i.gen_stats['birth_cooldown']+=dt
        if i.age>=i.gen_stats['birth_age'] and i.water>i.gen_stats['feel_thirsty'] and i.food>i.gen_stats['feel_hungry']:
            if i.gen_stats['birth_cooldown']>=3: birth(msto,i,dt)
        elif (not i.eating and i.food>i.gen_stats['feel_hungry']) or (i.water<i.gen_stats['feel_thirsty'] and i.food>i.gen_stats['feel_hungry']):
            thirsty(msto,i,dt)
        else:
            hungry(msto,i,dt)
        if i.food<=0 or i.water<=0:
            msto.characters.remove(i)
def hungry(msto,character,dt):
    cha=character
    if cha.food<cha.gen_stats['feel_full_food']:
        if cha.food<cha.gen_stats['feel_hungry'] or cha.eating:
            if not cha.eating: cha.direction=pygame.Vector2(0,0)
            if cha.food<cha.gen_stats['bad_hungry']:
                cha.speed=cha.gen_stats['max_speed']*(1-cha.gen_stats['nerf_ratio'])
            else:
                cha.speed=cha.gen_stats['max_speed']
            find_and_eat(msto,cha,dt)
            cha.eating=True
        else:
            cha.speed=cha.gen_stats['max_speed']
    if cha.food>=cha.gen_stats['feel_full_food']:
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
        cha.food-=dt*cha.gen_stats['normal_food_cost']*cha.gen_stats['ratio_move_cost']
        cha.water-=dt*cha.gen_stats['normal_water_cost']*cha.gen_stats['ratio_move_cost']
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)

def thirsty(msto,character,dt):
    cha=character
    if cha.water<cha.gen_stats['feel_full_water']:
        if cha.water<cha.gen_stats['feel_thirsty'] or cha.drinking:
            if not cha.drinking: cha.direction=pygame.Vector2(0,0)
            if cha.water<cha.gen_stats['bad_thirsty']:
                cha.speed=cha.gen_stats['max_speed']*(1-cha.gen_stats['nerf_ratio'])
            else:
                cha.speed=cha.gen_stats['max_speed']
            find_and_drink(msto,cha,dt)
            cha.drinking=True
        else:
            cha.speed=cha.gen_stats['max_speed']
    if cha.water>=cha.gen_stats['feel_full_water']:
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
            cha.water+=dt*10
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
        cha.water-=dt*cha.gen_stats['normal_water_cost']*cha.gen_stats['ratio_move_cost']
        cha.food-=dt*cha.gen_stats['normal_food_cost']*cha.gen_stats['ratio_move_cost']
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
        if i!=cha and i.gen_stats['birth_cooldown']>=3 and i.age>=i.gen_stats['birth_age'] and i.water>i.gen_stats['feel_thirsty'] and i.food>i.gen_stats['feel_hungry']:
            if i.rect.colliderect(cha.rect):
                birth=True
                baby=Character(0,(i.pos+cha.pos)*0.5)
                gen_diversity(baby,cha,i)
                msto.characters.append(baby)
                cha.gen_stats['birth_cooldown']=0
                i.gen_stats['birth_cooldown']=0
                break
            if i.rect.colliderect(cha.view_rect):
                target=i.pos
                break
    if birth:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    if not birth:
        cha.food-=dt*cha.gen_stats['normal_food_cost']*cha.gen_stats['ratio_move_cost']
        cha.water-=dt*cha.gen_stats['normal_water_cost']*cha.gen_stats['ratio_move_cost']
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)
def gen_diversity(cha,parent_1,parent_2):
    a=parent_1
    b=parent_2
    #stable
    cha.gen_stats['max_speed']=(a.gen_stats['max_speed']+b.gen_stats['max_speed'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.speed=cha.gen_stats['max_speed']
    cha.gen_stats['view']=(a.gen_stats['view']+b.gen_stats['view'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['nerf_ratio']=(a.gen_stats['nerf_ratio']+b.gen_stats['nerf_ratio'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['birth_age']=(a.gen_stats['birth_age']+b.gen_stats['birth_age'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['birth_cooldown']=(a.gen_stats['birth_cooldown']+b.gen_stats['birth_cooldown'])*0.5*(1+random.uniform(-0.01,0.01))
    
    #feel
    cha.gen_stats['feel_full_food']=(a.gen_stats['feel_full_food']+b.gen_stats['feel_full_food'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['feel_full_water']=(a.gen_stats['feel_full_water']+b.gen_stats['feel_full_water'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['bad_hungry']=(a.gen_stats['bad_hungry']+b.gen_stats['bad_hungry'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['bad_thirsty']=(a.gen_stats['bad_thirsty']+b.gen_stats['bad_thirsty'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['feel_hungry']=(a.gen_stats['feel_hungry']+b.gen_stats['feel_hungry'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['feel_thirsty']=(a.gen_stats['feel_thirsty']+b.gen_stats['feel_thirsty'])*0.5*(1+random.uniform(-0.01,0.01))
    
    #energy cost
    cha.gen_stats['normal_food_cost']=(a.gen_stats['normal_food_cost']+b.gen_stats['normal_food_cost'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['normal_water_cost']=(a.gen_stats['normal_water_cost']+b.gen_stats['normal_water_cost'])*0.5*(1+random.uniform(-0.01,0.01))
    cha.gen_stats['ratio_move_cost']=(a.gen_stats['ratio_move_cost']+b.gen_stats['ratio_move_cost'])*0.5*(1+random.uniform(-0.01,0.01))
    
    cha.rect=pygame.Rect(cha.pos.x,cha.pos.y,cha.w,cha.w)
    cha.view_rect=pygame.Rect(cha.pos.x+cha.w/2-cha.gen_stats['view']/2,cha.pos.y+cha.w/2-cha.gen_stats['view']/2,cha.gen_stats['view'],cha.gen_stats['view'])