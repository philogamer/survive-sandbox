import pygame
import random
import math
from information import *
pygame.init()
pygame.mixer.init()
pygame.font.init()
font=pygame.font.Font(resource_path('assets/font.ttf'),30)

def write(text,font,color,position,screen):
    screen.blit(font.render(text,True,color),position)

def button(msto,mouse_pos):
    setting_button(msto,mouse_pos)
    choose_feature(mouse_pos,type_info,msto.choose_buttons)
    if type_info['graph']['on']: 
        dic=show_graph_info
        button_list=msto.graph_buttons
    elif type_info['pie']['on']: 
        dic=show_pie_info
        button_list=msto.pie_buttons
    elif type_info['bar']['on']: 
        dic=show_bar_info
        button_list=msto.bar_buttons
    choose_feature(mouse_pos,dic,button_list)
def choose_feature(mouse_pos,dic,button_list):
    for i in range(len(dic)):
        a=button_list[i]
        if a.rect.collidepoint(mouse_pos) and pygame.mouse.get_just_pressed()[0]:
            key=list(dic)[i]
            for j in list(dic):
                dic[j]['on']=False
            dic[key]['on']=True      
def setting_button(msto,mouse_pos):
    a=msto.setting_button
    if a.rect.collidepoint(mouse_pos) and pygame.mouse.get_just_pressed()[0]:
        msto.setting_on=not msto.setting_on
        
def draw(msto):
    screen.fill(msto.screen_color)
    for i in msto.waters:
        i.draw(msto.screen_color)
    for i in msto.foods+msto.old_foods:
        i.draw()
    for i in msto.characters:
        i.draw()
    draw_setting_screen(msto)
def draw_setting_screen(msto):
    info=msto.info
    pie=msto.pie
    bar=msto.bar
    settingscreen.fill((0,0,0,200))
    if msto.setting_on:
        screen.blit(settingscreen)
        msto.setting_button.draw(True)
        key=''
        for i in range(len(list(type_info))):
            name=list(type_info)[i]
            on=type_info[name]['on']
            if on: key=name
            msto.choose_buttons[i].draw(on)
            write(type_info[name]['script'],font,(240,240,240),(msto.choose_buttons[i].pos.x+50,msto.choose_buttons[i].pos.y-7),screen)
        if type_info['graph']['on']: 
            dic=show_graph_info
            button_list=msto.graph_buttons
        elif type_info['pie']['on']: 
            dic=show_pie_info
            button_list=msto.pie_buttons
        elif type_info['bar']['on']: 
            dic=show_bar_info
            button_list=msto.bar_buttons
        for i in range(len(list(dic))):
            name=list(dic)[i]
            on=dic[name]['on']
            if on: key=name
            button_list[i].draw(on)
            write(dic[name]['script'],font,(240,240,240),(button_list[i].pos.x+50,button_list[i].pos.y-7),screen)
        if type_info['graph']['on']:draw_graph(info,key)
        elif type_info['pie']['on']:
            take_percentage(msto,key)
            draw_pie(pie,key)
        elif type_info['bar']['on']:
            take_info_for_bar(msto,key)
            draw_bar(bar,key)
    else:
        msto.setting_button.draw(False)
def take_percentage(msto,key):
    ratio=1/len(msto.characters)
    for i in list(msto.pie.moment_store):
        for j in list(msto.pie.moment_store[i]):
            msto.pie.moment_store[i][j]['percent']=0
    if key in ['age_structure','thirst_and_hun_gene','birth_age_position']:#features that compare with a threshold
        if key=='age_structure':
            for i in msto.characters:
                i.pie_gen_stats['age']=i.age/i.gen_stats_graph['life_span']
        cha_variable=show_pie_info[key]['key_link']
        last_threshold=0
        for j in range(len(show_pie_info[key]['threshold'])):
            threshold=show_pie_info[key]['threshold'][j]
            a=list(msto.pie.moment_store[key])[j]
            for i in msto.characters:
                if i.pie_gen_stats[cha_variable]<threshold and i.pie_gen_stats[cha_variable]>=last_threshold:
                    msto.pie.moment_store[key][a]['percent']+=ratio
            last_threshold=threshold
        b=list(msto.pie.moment_store[key])[len(show_pie_info[key]['threshold'])]
        msto.pie.moment_store[key][b]['percent']=1
        for j in range(len(show_pie_info[key]['threshold'])):
            a=list(msto.pie.moment_store[key])[j]
            msto.pie.moment_store[key][b]['percent']-=round(msto.pie.moment_store[key][a]['percent'],2)
    elif key in['energy_structure']: #plus small parts
        for i in msto.characters:
            for j in list(msto.pie.moment_store[key]):
                msto.pie.moment_store[key][j]['percent']+=i.pie_stats[j]*ratio
    elif key in['dead_reason']: #small feature store through time divide with a sum
        if key in ['dead_reason']:
            if msto.stc.store[show_pie_info[key]['sum']]==0:
                for i in range(len(list(msto.pie.moment_store[key]))):
                    name=list(msto.pie.moment_store[key])[i]
                    msto.pie.moment_store[key][name]['percent']=0
                    if name=='none':
                        msto.pie.moment_store[key][name]['percent']=1
                return
        s=msto.stc.store[show_pie_info[key]['sum']]
        for i in show_pie_info[key]['part']:
            a=msto.stc.store[i]
            msto.pie.moment_store[key][i]['percent']=a/s
        msto.pie.moment_store[key]['none']['percent']=0
            
def position_for_pie(pie,key):
    center=pygame.Vector2(435,275)
    r=185
    pos=pygame.Vector2(center)-pygame.Vector2(0,r)
    angle=-90
    for i in list(pie.moment_store[key]):
        pie.moment_store[key][i]['pos1']=pygame.Vector2(pos)
        angle+=pie.moment_store[key][i]['percent']*360
        pos.x=center.x+(r-3)*math.cos(math.radians(angle))
        pos.y=center.y+(r-3)*math.sin(math.radians(angle))
        pie.moment_store[key][i]['pos2']=pygame.Vector2(pos)
def draw_pie(pie,key):
    mouse_pos=pygame.Vector2(pygame.mouse.get_pos())
    points=[]
    center=pygame.Vector2(435,275)
    r=185
    pos=pygame.Vector2(center)-pygame.Vector2(0,r)
    points.append(tuple(pos))
    position_for_pie(pie,key)
    for i in list(pie.moment_store[key]):
        if pie.moment_store[key][i]['percent']!=0:
            points.append(tuple(pie.moment_store[key][i]['pos2']))
        if round(pie.moment_store[key][i]['percent']*100,2)==100.00:
            if tuple(pos) in points: points.remove(tuple(pos))
    points.pop(len(points)-1)
    for i in points:
        pygame.draw.line(screen,(90,90,90),center,i,6)
    write('PERCENT IN THIS MOMENT',font,(240,240,240),(150,10),screen)
    pygame.draw.circle(screen,(90,90,90),center,r,6)
    if pygame.math.Vector2.magnitude(mouse_pos-center)<r:
        locate=mouse_pos-center
        angle=(math.degrees(math.atan2(locate.y,locate.x))+90)%360
        percent=angle/360
        for i in list(pie.moment_store[key]):
            if pie.moment_store[key][i]['percent']>percent:
                write(str(round(pie.moment_store[key][i]['percent']*100,2))+'%',font,(255,70,200),mouse_pos-pygame.Vector2(0,30),screen)
                write(pie.moment_store[key][i]['script'],font,(255,70,200),mouse_pos-pygame.Vector2(0,60),screen)
                break
            percent-=pie.moment_store[key][i]['percent']
def take_info_for_bar(msto,key):
    ratio=1/len(msto.characters)
    for i in list(msto.bar.moment_store):
        for j in list(msto.bar.moment_store[i]):
            msto.bar.moment_store[i][j]['percent']=0
    if key in ['state']: #variety value of one variable of character
        cha_variable=show_bar_info[key]['key_link']
        for i in msto.characters:
            take=i.bar_stats[cha_variable]
            msto.bar.moment_store[key][take]['percent']+=ratio
    elif key in ['dead_reason']: #variety value of one variable of system
        s=max(msto.stc.store[show_bar_info[key]['sum']],1)
        for i in show_bar_info[key]['part']:
            a=msto.stc.store[i]
            msto.bar.moment_store[key][i]['percent']=a/s
            msto.bar.moment_store[key][i]['value']=a
def position_for_bar(bar,key):
    if key in ['state','dead_reason']: #percent
        w=700/len(list(bar.moment_store[key]))
        max_l=350
        for i in range(len(list(bar.moment_store[key]))):
            name=list(bar.moment_store[key])[i]
            percent=bar.moment_store[key][name]['percent']
            bar.moment_store[key][name]['rect']=(80+i*w,460-percent*max_l,w,percent*max_l)
def draw_bar(bar,key):
    mouse_pos=pygame.Vector2(pygame.mouse.get_pos())
    position_for_bar(bar,key)
    write('FEATURE DISTRIBUTION',font,(240,240,240),(150,10),screen)
    for i in list(bar.moment_store[key]):
        rect_tuple=bar.moment_store[key][i]['rect']
        rect=pygame.Rect(rect_tuple[0],rect_tuple[1],rect_tuple[2],rect_tuple[3])
        pygame.draw.rect(screen,(90,90,90),rect)
        pygame.draw.rect(screen,(200,0,0),rect,3)
        write(bar.moment_store[key][i]['script'],font,(255,70,200),(rect_tuple[0]+1,rect_tuple[1]-60),screen)
    pygame.draw.line(screen,(0,0,250),(70,465),(70,90),10)
    pygame.draw.line(screen,(0,0,250),(70,460),(800,460),10)
    for i in list(bar.moment_store[key]):
        rect_tuple=bar.moment_store[key][i]['rect']
        rect=pygame.Rect(rect_tuple[0],rect_tuple[1],rect_tuple[2],rect_tuple[3])
        if rect.collidepoint(mouse_pos):
            if key in ['state']:
                write(str(round(bar.moment_store[key][i]['percent']*100,2))+'%',font,(255,70,200),mouse_pos-pygame.Vector2(0,30),screen)
            elif key in ['dead_reason']:
                write(str(bar.moment_store[key][i]['value']),font,(255,70,200),mouse_pos-pygame.Vector2(0,30),screen)
def draw_graph(info,key):
    mouse_pos=pygame.Vector2(pygame.mouse.get_pos())
    line_list=[]
    max=0
    for j in info.list_store[key]:
        if j>max: max=j
    a=0
    for k in info.list_store[key]:
        x=a*6+80
        y=-k/max*350+460
        line_list.append((x,y))
        a+=1
    write('AVERAGE VALUE GRAPH',font,(240,240,240),(150,10),screen)
    if len(line_list)>1:pygame.draw.lines(screen,(200,0,0),False,line_list,6)
    pygame.draw.line(screen,(0,0,250),(70,465),(70,90),10)
    pygame.draw.line(screen,(0,0,250),(70,460),(800,460),10)
    for i in range(len(line_list)):
        if pygame.math.Vector2.magnitude(mouse_pos-pygame.Vector2(line_list[i]))<=2.5:
            num=round(info.list_store[key][i],2)
            write(str(num),font,(255,70,200),pygame.Vector2(line_list[i])-pygame.Vector2(20,50),screen)
def take_average(msto):
    info=msto.info
    for i in range(len(info.moment_store)):
        key=list(info.list_store)[i]
        info.moment_store[key]=0
    average_ratio=1/(len(msto.characters))
    for cha in msto.characters:
        for i in range(len(cha.gen_stats_graph)):
            key=list(cha.gen_stats_graph)[i]
            info.moment_store[key]+=cha.gen_stats_graph[key]*average_ratio
        info.moment_store['age']+=cha.age*average_ratio
    for i in range(len(info.list_store)):
        key=list(info.list_store)[i]
        if key=='number':
            info.list_store[key].append(len(msto.characters))
        else:
            info.list_store[key].append(info.moment_store[key])
        if len(info.list_store[key])>120:info.list_store[key].pop(0)

def set_up(msto):
    for i in range(len(list(type_info))):
        x=150
        y=500+i*70
        msto.choose_buttons.append(Button(pygame.Vector2(x,y)))
    for i in range(len(list(show_graph_info))):
        x=850
        y=10+i*40
        msto.graph_buttons.append(Button(pygame.Vector2(x,y)))
    for i in range(len(list(show_pie_info))):
        x=850
        y=10+i*40
        msto.pie_buttons.append(Button(pygame.Vector2(x,y)))
    for i in range(len(list(show_bar_info))):
        x=850
        y=10+i*40
        msto.bar_buttons.append(Button(pygame.Vector2(x,y)))
    msto.setting_button=Button(pygame.Vector2(1350,20))
def born_first(msto,number):
    gacha=list(range(0,60))
    a=0
    while a<number:
        pos=random.choice(gacha)
        cha=Character(pos,pygame.Vector2(-1,-1))
        msto.characters.append(cha)
        cha.set_up()
        sense_guess(msto,cha)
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
        for i in range(y-5,y+heigth+5+1):
            if i in gacha_y: gacha_y.remove(i)

        a+=width*heigth
        if not gacha_x or not gacha_y: break
def born_food(msto,number):
    a=0
    while a<number:
        pos=pygame.Vector2(random.randint(0,1400),random.randint(0,700))
        msto.foods.append(Food(pos))
        a+=1

def life(msto,dt):
    for cha in msto.characters:
        drowning,depth=drown(msto,cha,dt)
        sense(msto,cha,depth)
        cha.age+=dt
        cha.water-=cha.gen_stats_graph['normal_water_cost']*dt
        cha.food-=cha.gen_stats_graph['normal_food_cost']*dt
        memory(cha,dt)
        if cha.timer['birth']<cha.gen_stats_graph['birth_cooldown']: cha.timer['birth']+=dt
        check_state(cha)
        if cha.bar_stats['state']=='born': birth(msto,cha,dt)
        elif cha.bar_stats['state']=='hungry': hungry(msto,cha,dt)
        elif cha.bar_stats['state']=='thirsty': thirsty(msto,cha,dt)
        elif cha.bar_stats['state']=='explore': curiousity(msto,cha,dt)
        consider_go(msto,cha)
        injury(cha,dt)
        if cha.food<=0 or cha.water<=0 or cha.age>cha.gen_stats_graph['life_span'] or drowning or cha.blood<=0:
            msto.stc.store['dead_sum']+=1
            msto.characters.remove(cha)
            if cha.age>cha.gen_stats_graph['life_span']: msto.stc.store['old']+=1
            elif cha.blood<=0: msto.stc.store['blood_loss']+=1
            elif drowning: msto.stc.store['drown']+=1
            elif cha.water<=0: msto.stc.store['thirsty']+=1
            elif cha.food<=0: msto.stc.store['hungry']+=1
def check_state(cha):
    cha.bar_stats['state']='rest'
    if cha.food>cha.gen_stats_graph['feel_hungry']:a=1+(cha.food-cha.gen_stats_graph['feel_hungry'])/(cha.gen_stats_graph['feel_full_food']-cha.gen_stats_graph['feel_hungry'])
    else: a=cha.food/cha.gen_stats_graph['feel_hungry']*0.1
    if cha.water>cha.gen_stats_graph['feel_thirsty']: b=1+(cha.water-cha.gen_stats_graph['feel_thirsty'])/(cha.gen_stats_graph['feel_full_water']-cha.gen_stats_graph['feel_thirsty'])
    else: b=cha.water/cha.gen_stats_graph['feel_thirsty']*0.1
    if cha.eating: a*=0.8
    if cha.drinking: b*=0.8
    b*=cha.pie_gen_stats['thirst_weight']
    if a>b:
        cha.bar_stats['state']='thirsty'
    else:
        cha.bar_stats['state']='hungry'
    
    if cha.food>cha.gen_stats_graph['feel_hungry'] and cha.water>cha.gen_stats_graph['feel_thirsty']:
        if cha.timer['nothing_to_do']>=cha.gen_stats_graph['curious_start'] :
            cha.bar_stats['state']='explore'
        if cha.age>=cha.gen_stats_graph['birth_age'] and cha.timer['birth']>=cha.gen_stats_graph['birth_cooldown']:
            cha.bar_stats['state']='born'

def consider_go(msto,cha):
    for i in cha.wait_danger_memory:
        if not cha.rect.colliderect(i):
            cha.wait_danger_memory.remove(i)
            cha.danger_memory.append(i)
            cha.timer['danger_memory'].append(0)
    angle_choices=list(range(90,271))
    for i in cha.danger_memory:
        if cha.rect.colliderect(i):
            angle=random.choice(angle_choices)
            cha.direction=pygame.math.Vector2.rotate(cha.direction,angle)
            if cha.target:
                if cha.target[0] in (msto.characters+msto.foods+msto.old_foods+msto.waters):
                    cha.cannot_target.append(cha.target[0])
            break
    for i in cha.cannot_target:
        if i not in (msto.characters+msto.foods+msto.old_foods+msto.waters):
            cha.cannot_target.remove(i)
def injury(cha,dt):
    cha.blood=min(1,cha.blood)
    if cha.direction!=pygame.Vector2(0,0):
        risk=0.008*(cha.speed/100)**2*(1-cha.gen_stats_graph['careful'])
        if random.uniform(0,1)<risk:
            cha.blood-=random.uniform(0.1,0.2)
    if cha.blood<1:
        cha.blood-=cha.speed/100*0.03*dt
        if cha.food>cha.gen_stats_graph['recovery']*dt:
            cha.blood+=cha.gen_stats_graph['recovery']*dt
            cha.food-=cha.gen_stats_graph['recovery']*dt
def drown(msto,cha,dt):
    max_water_depth=0
    for i in msto.waters:
        if i.rect.colliderect(cha.rect):
            center=cha.pos+pygame.Vector2(cha.w/2,cha.w/2)
            d=pygame.math.Vector2.magnitude((i.pos+i.deep_center)-center)
            ratio=d/math.sqrt(i.w**2+i.h**2)
            water_depth=i.store-ratio*i.store
            max_water_depth=max(max_water_depth,water_depth)
            if water_depth>cha.gen_stats_graph['height']:
                if cha.pos not in cha.danger_memory: 
                    rect=cha.rect.copy()
                    cha.wait_danger_memory.append(rect)
    if max_water_depth>cha.gen_stats_graph['height']: 
        cha.breath+=dt
        if cha.pos not in cha.danger_memory: 
            rect=cha.view_rect.copy()
            cha.wait_danger_memory.append(rect)
    else: cha.breath-=1.5*dt
    cha.breath=max(0,cha.breath)
    return cha.breath>cha.gen_stats_graph['breath_hold'],max_water_depth
def depth(cha):
    a=-1
    time=0
    loot=[]
    if len(cha.touch_dic['depth'])>1/cha.gen_stats_graph['depth_scare']+2:
        cha.touch_dic['depth'].pop(0)
    for i in cha.touch_dic['depth']:
        if i>a and a>=0:
            time+=1
            loot.append(i)
        a=i
    if time>=1/cha.gen_stats_graph['depth_scare']: 
        cha.back=True
        cha.touch_dic['depth']=loot.copy()
def feel_range(cha):
    dic=cha.sense
    for key in dic['check_range']:
        space=max(round(100-cha.gen_stats_graph[key]*100),1)
        range_list=[]
        a=cha.gen_stats_graph[key+'_bot']
        for i in range(round(cha.gen_stats_graph[key+'_bot'])+space,round(cha.gen_stats_graph[key+'_top'])+space,space):
            if i>cha.gen_stats_graph[key+'_top']: i=cha.gen_stats_graph[key+'_top']
            range_list.append((a,i))
            a=i
        dic[key+'_list']=range_list.copy()
def sense_guess(msto,cha):
    feel_range(cha)
    for obj in list(cha.sense):
        if obj in ['food']: test=msto.food_test
        elif obj in ['water']: test=msto.water_test
        elif obj in ['old_food']: test=msto.old_food_test
        elif obj in ['character']: test=cha
        else:continue
        for key in list(cha.sense[obj]):
            for j in cha.sense[key+'_list']:
                if j[0]<=test.physical[key]<=j[1]:
                    if j[0]<=msto.food_test.physical[key]<=j[1]:
                        cha.sense[obj][key].append('food')
                    if j[0]<=msto.old_food_test.physical[key]<=j[1]:
                        cha.sense[obj][key].append('old_food')
                    if j[0]<=msto.water_test.physical[key]<=j[1]:
                        cha.sense[obj][key].append('water')
                    if j[0]<=cha.physical[key]<=j[1]:
                        cha.sense[obj][key].append('character')
                    break
def sense(msto,character,depth_var):
    cha=character
    for key in list(cha.touch_dic):
        if key not in ['check_range','depth']:cha.touch_dic[key]=[]
    for key in list(cha.vision_dic):
        if key not in ['check_range']:cha.vision_dic[key]=[]
    cha.vision=[]
    cha.touch=[]
    for key in ['water','food','old_food','character']:
        if key=='water': check_list=msto.waters
        elif key=='food': check_list=msto.foods
        elif key=='old_food': check_list=msto.old_foods
        elif key=='character': check_list=msto.characters
        for i in check_list:
            if i!=cha:
                if i.rect.colliderect(cha.rect):
                    cha.touch_dic['soft'].append([i,cha.sense[key]['soft']])
                if i.rect.colliderect(cha.view_rect):
                    cha.vision_dic['color'].append([i,cha.sense[key]['color']])
                
    if abs(cha.touch_dic['depth'][len(cha.touch_dic['depth'])-1]-depth_var)>=cha.gen_stats_graph['height']*(1-cha.gen_stats_graph['depth_feel']):
        cha.touch_dic['depth'].append(depth_var)
    depth(cha)
def memory(character,dt):
    cha=character
    far=0
    if cha.ignore['list']: a_for_ignore=cha.ignore['list'][0]
    count=0
    while True:
        if count>(len(cha.ignore['list'])-1):
            break
        i=count
        if not cha.ignore['list'][i].rect.colliderect(cha.rect):
            cha.ignore['time'][i]+=dt
        else:
            cha.ignore['time'][i]=0
        if cha.ignore['time'][i]>=cha.gen_stats_graph['ignore_long']:
            cha.ignore['list'].pop(i)
            cha.ignore['time'].pop(i)
            count-=1
        elif cha.ignore['time'][i]>far:
            a_for_ignore=cha.ignore['list'][i]
            far=cha.ignore['time'][i]
        count+=1
    if len(cha.ignore['list'])>round(cha.gen_stats_graph['ignore_capacity']):
        cha.ignore['list'].remove(a_for_ignore)
    for i in cha.timer['memory']:
        num=cha.timer['memory'].index(i)
        i+=dt
        cha.timer['memory'][num]=i
        if i>=cha.gen_stats_graph['memory_long']:
            cha.memory.pop(num)
            cha.timer['memory'].remove(i)
    if len(cha.memory)>round(cha.gen_stats_graph['memory_capacity']):
        cha.memory.pop(0)
        cha.timer['memory'].pop(0)
    for i in cha.timer['danger_memory']:
        num=cha.timer['danger_memory'].index(i)
        i+=dt
        cha.timer['danger_memory'][num]=i
        if i>=cha.gen_stats_graph['danger_memory_long']:
            cha.danger_memory.pop(num)
            cha.timer['danger_memory'].remove(i)
    if len(cha.danger_memory)>round(cha.gen_stats_graph['danger_memory_capacity']):
        cha.danger_memory.pop(0)
        cha.timer['danger_memory'].pop(0)
    
def curiousity(msto,character,dt):
    cha=character
    if cha.timer['explore']<cha.gen_stats_graph['curious_long']:
        cha.timer['explore']+=dt
        curiousity_move(msto,cha,dt)
    else: 
        cha.timer['nothing_to_do']=0
        cha.timer['explore']=0
        cha.direction=pygame.Vector2(0,0)
    
def curiousity_move(msto,cha,dt):
    if cha.back: 
        cha.direction=pygame.math.Vector2.rotate(cha.direction,random.randint(90,270))
        cha.back=False
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0) or cha.search_time>=cha.gen_stats_graph['persistence']:
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        if loot!=pygame.Vector2(0,0):cha.direction=pygame.math.Vector2.normalize(loot)
        else: cha.direction=pygame.Vector2(0,0)
        cha.search_time=0
    for key in list(cha.touch_dic):
        if key in ['soft']:
            for j in cha.touch_dic[key]:
                if 'water' in j[1]:
                    if isinstance(j[0],Water):
                        if cha.pos not in cha.memory: 
                            cha.memory.append(pygame.Vector2(cha.pos))
                            cha.timer['memory'].append(0)
                            break
    cha.gen_stats_graph['ratio_move_cost']=((cha.speed)/100)*1.5
    if cha.direction!=pygame.Vector2(0,0): 
        cha.direction=pygame.math.Vector2.normalize(cha.direction) 
        cha.food-=dt*cha.gen_stats_graph['normal_food_cost']*cha.gen_stats_graph['ratio_move_cost']
        cha.water-=dt*cha.gen_stats_graph['normal_water_cost']*cha.gen_stats_graph['ratio_move_cost']
    cha.move(dt)
       
def hungry(msto,character,dt):
    cha=character
    if cha.food<cha.gen_stats_graph['feel_full_food']:
        if cha.food<cha.gen_stats_graph['feel_hungry'] or cha.eating:
            if not cha.eating: cha.direction=pygame.Vector2(0,0)
            if cha.food<cha.gen_stats_graph['bad_hungry'] and cha.water<cha.gen_stats_graph['bad_thirsty']:
                cha.speed=cha.gen_stats_graph['normal_speed']*(1-cha.gen_stats_graph['nerf_ratio'])
            else:
                cha.speed=cha.gen_stats_graph['normal_speed']
            find_and_eat(msto,cha,dt)
            cha.eating=True
            cha.timer['nothing_to_do']=0
            cha.timer['explore']=0
        else:
            cha.speed=cha.gen_stats_graph['normal_speed']
            cha.timer['nothing_to_do']+=dt
            cha.bar_stats['state']='rest'
    if cha.food>=cha.gen_stats_graph['feel_full_food']:
        cha.eating=False
        cha.timer['nothing_to_do']+=dt
        cha.bar_stats['state']='rest'
def find_and_eat(msto,cha,dt):
    eat=False
    target=pygame.Vector2(-10,-10)
    if cha.back:  
        cha.direction=pygame.math.Vector2.rotate(cha.direction,random.randint(90,270))
        cha.back=False
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0) or cha.search_time>=cha.gen_stats_graph['persistence']:
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        cha.direction=pygame.math.Vector2.normalize(loot)
        cha.search_time=0
    if cha.ignore['check_type']!='food':
        cha.ignore['check_type']='food'
        cha.ignore['list']=[]
        cha.ignore['time']=[]
    for key in list(cha.touch_dic):
        if key in ['soft']:
            for j in cha.touch_dic[key]:
                if 'food' in j[1] and j[0] not in cha.ignore['list']:
                    if 'old_food' in j[1]:
                        if random.uniform(0,1)<0.5: continue
                    eat=True
                    if isinstance(j[0],Food):
                        i=j[0]
                        cha.food+=1
                        msto.foods.remove(i)
                    elif isinstance(j[0],Old_food):
                        i=j[0]
                        cha.food+=0.5
                        cha.blood-=random.uniform(0.01,0.02)
                        msto.old_foods.remove(i)
                    else: 
                        cha.ignore['list'].append(j[0])
                        cha.ignore['time'].append(0)
                    break
    for key in list(cha.vision_dic):
        if key in ['color']:
            for j in cha.vision_dic[key]:
                if 'food' in j[1]:
                    i=j[0]
                    if i not in cha.cannot_target:
                        target=i.pos 
                        cha.target=j
                        break
    if eat:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        if target!=cha.pos: cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
        if cha.food<cha.gen_stats_graph['bad_hungry'] and cha.water<cha.gen_stats_graph['bad_thirsty']:
            cha.speed=cha.gen_stats_graph['run_speed']*(1-cha.gen_stats_graph['nerf_ratio'])
        else:
            cha.speed=cha.gen_stats_graph['run_speed']
    else: cha.search_time+=dt
    cha.gen_stats_graph['ratio_move_cost']=((cha.speed)/100)*1.5/cha.ratio_when_borned
    if not eat:
        cha.food-=dt*cha.gen_stats_graph['normal_food_cost']*cha.gen_stats_graph['ratio_move_cost']
        cha.water-=dt*cha.gen_stats_graph['normal_water_cost']*cha.gen_stats_graph['ratio_move_cost']
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)

def thirsty(msto,character,dt):
    cha=character
    if cha.water<cha.gen_stats_graph['feel_full_water']:
        if cha.water<cha.gen_stats_graph['feel_thirsty'] or cha.drinking:
            if not cha.drinking: cha.direction=pygame.Vector2(0,0)
            if cha.food<cha.gen_stats_graph['bad_hungry'] and cha.water<cha.gen_stats_graph['bad_thirsty']:
                cha.speed=cha.gen_stats_graph['normal_speed']*(1-cha.gen_stats_graph['nerf_ratio'])
            else:
                cha.speed=cha.gen_stats_graph['normal_speed']
            find_and_drink(msto,cha,dt)
            cha.drinking=True
            cha.timer['nothing_to_do']=0
            cha.timer['explore']=0
        else:
            cha.speed=cha.gen_stats_graph['normal_speed']
            cha.timer['nothing_to_do']+=dt
            cha.bar_stats['state']='rest'
    if cha.water>=cha.gen_stats_graph['feel_full_water']:
        cha.drinking=False
        cha.timer['nothing_to_do']+=dt
        cha.bar_stats['state']='rest'
def find_and_drink(msto,cha,dt):
    drink=False
    target=pygame.Vector2(-10,-10)
    if cha.back:  
        cha.direction=pygame.math.Vector2.rotate(cha.direction,random.randint(90,270))
        cha.back=False
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0) or cha.search_time>=cha.gen_stats_graph['persistence']:
        if cha.memory:
            nearest=cha.memory[len(cha.memory)-1]
            if round(cha.gen_stats_graph['think_range'])!=0:
                a=round(cha.gen_stats_graph['think_range'])
                if a>len(cha.memory): 
                    a=len(cha.memory)
                check_list=cha.memory[(len(cha.memory)-a):]
                nearest=pygame.Vector2(-10000,-10000)
                for i in check_list:
                    if pygame.math.Vector2.magnitude(cha.pos-i)<pygame.math.Vector2.magnitude(cha.pos-nearest):
                        nearest=i
            loot=nearest-cha.pos
        else:
            a,b,c,d=-1,1,-1,1
            if cha.pos.x>=(1400-cha.w/2): b=0
            if cha.pos.x<=(0+cha.w/2): a=0
            if cha.pos.y<=(0+cha.w/2): c=0
            if cha.pos.y>=(700-cha.w/2): d=0
            loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        if loot!=pygame.Vector2(0,0):cha.direction=pygame.math.Vector2.normalize(loot)
        else: cha.direction=pygame.Vector2(0,0)
        cha.search_time=0
    if cha.ignore['check_type']!='water':
        cha.ignore['check_type']='water'
        cha.ignore['list']=[]
        cha.ignore['time']=[]
    for key in list(cha.touch_dic):
        if key in ['soft']:
            for j in cha.touch_dic[key]:
                if 'water' in j[1] and j[0] not in cha.ignore['list']:
                    drink=True
                    cha.decided=False
                    if not isinstance(j[0],Water):
                        cha.ignore['list'].append(j[0])
                        cha.ignore['time'].append(0)
                    if isinstance(j[0],Water) and j[0].store>=dt*10:
                        i=j[0]
                        cha.water+=dt*10
                        i.store-=dt*10
                        if cha.pos not in cha.memory: 
                            cha.memory.append(pygame.Vector2(cha.pos))
                            cha.timer['memory'].append(0)
                        break
    for key in list(cha.vision_dic):
        if key in ['color']:
            for j in cha.vision_dic[key]:
                if 'water' in j[1] and not cha.decided :
                    i=j[0]
                    if not isinstance(i,Water):
                        if random.uniform(0,1)>0.7: continue
                        else: 
                            if i not in cha.cannot_target:
                                target=i.pos 
                                cha.target=j
                                break
                    if isinstance(i,Water) and not i.store<=0:
                        if i not in cha.cannot_target:
                            cha.target=j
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
                            break
    if drink:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        if target!=cha.pos: cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
        if cha.food<cha.gen_stats_graph['bad_hungry'] and cha.water<cha.gen_stats_graph['bad_thirsty']:
            cha.speed=cha.gen_stats_graph['run_speed']*(1-cha.gen_stats_graph['nerf_ratio'])
        else:
            cha.speed=cha.gen_stats_graph['run_speed']
    else: cha.search_time+=dt
    cha.gen_stats_graph['ratio_move_cost']=((cha.speed)/100)*1.5/cha.ratio_when_borned
    if not drink:
        cha.water-=dt*cha.gen_stats_graph['normal_water_cost']*cha.gen_stats_graph['ratio_move_cost']
        cha.food-=dt*cha.gen_stats_graph['normal_food_cost']*cha.gen_stats_graph['ratio_move_cost']
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)
def birth(msto,cha,dt):
    cha.timer['nothing_to_do']=0
    cha.timer['explore']=0
    target=pygame.Vector2(-10,-10)
    birth=False
    if cha.back:  
        cha.direction=pygame.math.Vector2.rotate(cha.direction,random.randint(90,270))
        cha.back=False
    if cha.pos.x>=(1400-cha.w/2) or cha.pos.x<=(0+cha.w/2) or cha.pos.y<=(0+cha.w/2) or cha.pos.y>=(700-cha.w/2) or cha.direction==pygame.Vector2(0,0) or cha.search_time>=cha.gen_stats_graph['persistence']:
        a,b,c,d=-1,1,-1,1
        if cha.pos.x>=(1400-cha.w/2): b=0
        if cha.pos.x<=(0+cha.w/2): a=0
        if cha.pos.y<=(0+cha.w/2): c=0
        if cha.pos.y>=(700-cha.w/2): d=0
        loot=pygame.Vector2(random.uniform(a,b),random.uniform(c,d))
        cha.direction=pygame.math.Vector2.normalize(loot)
        cha.search_time=0
    if cha.ignore['check_type']!='character':
        cha.ignore['check_type']='character'
        cha.ignore['list']=[]
        cha.ignore['time']=[]
    for key in list(cha.touch_dic):
        if key in ['soft']:
            for j in cha.touch_dic[key]:
                if 'character' in j[1] and j[0] not in cha.ignore['list']:
                    if not isinstance(j[0],Character):
                        cha.ignore['list'].append(j[0])
                        cha.ignore['time'].append(0)
                        birth=True
                        break
                    if isinstance(j[0],Character):
                        i=j[0]
                        if isinstance(cha.target[0],Character):
                            if not (i.timer['birth']>=i.gen_stats_graph['birth_cooldown'] and i.age>=i.gen_stats_graph['birth_age'] and i.water>i.gen_stats_graph['feel_thirsty'] and i.food>i.gen_stats_graph['feel_hungry']):
                                cha.ignore['list'].append(j[0])
                                cha.ignore['time'].append(0)
                                break
                        if i!=cha and i.timer['birth']>=i.gen_stats_graph['birth_cooldown'] and i.age>=i.gen_stats_graph['birth_age'] and i.water>i.gen_stats_graph['feel_thirsty'] and i.food>i.gen_stats_graph['feel_hungry']:
                            birth=True
                            baby=Character(0,(i.pos+cha.pos)*0.5)
                            gen_diversity(baby,cha,i)
                            sense_guess(msto,baby)
                            msto.characters.append(baby)
                            cha.food-=cha.gen_stats_graph['birth_cost']
                            cha.water-=cha.gen_stats_graph['birth_cost']
                            i.food-=i.gen_stats_graph['birth_cost']
                            i.water-=i.gen_stats_graph['birth_cost']
                            cha.timer['birth']=0
                            i.timer['birth']=0
                            break
    for key in list(cha.vision_dic):
        if key in ['color']:
            for j in cha.vision_dic[key]:
                if 'character' in j[1]:
                    i=j[0]
                    if i not in cha.cannot_target:
                        target=i.pos 
                        cha.target=j
                        break
                    
    if birth:
        cha.direction=pygame.Vector2(0,0)
    elif target!=pygame.Vector2(-10,-10):
        if target!=cha.pos: cha.direction=pygame.math.Vector2.normalize(target-cha.pos)
    else: cha.search_time+=dt
    cha.gen_stats_graph['ratio_move_cost']=((cha.speed)/100)*1.5/cha.ratio_when_borned
    if not birth:
        cha.food-=dt*cha.gen_stats_graph['normal_food_cost']*cha.gen_stats_graph['ratio_move_cost']
        cha.water-=dt*cha.gen_stats_graph['normal_water_cost']*cha.gen_stats_graph['ratio_move_cost']
    if cha.direction!=pygame.Vector2(0,0): cha.direction=pygame.math.Vector2.normalize(cha.direction)
    cha.move(dt)
def gen_diversity(cha,parent_1,parent_2):
    a=parent_1
    b=parent_2
    c=a.age/a.gen_stats_graph['life_span']/0.3
    d=b.age/b.gen_stats_graph['life_span']/0.3
    if a.age/a.gen_stats_graph['life_span']>0.45:
        c=1/c
    if b.age/b.gen_stats_graph['life_span']>0.45:
        d=1/d
        
    cha.ratio_when_borned=(c+d)*0.5
    for i in range(len(cha.gen_stats_graph)):
        key=list(cha.gen_stats_graph)[i]
        if key in ['view','color','color_top','soft','soft_top','depth_feel','normal_speed','breath_hold','focus','height','memory_capacity','memory_long','danger_memory_capacity','danger_memory_long','ignore_capacity','ignore_long','think_range','feel_full_food','feel_full_water','feel_hungry','feel_thirsty','birth_cost']:#nerf
            cha.gen_stats_graph[key]=max((a.gen_stats_graph[key]/a.ratio_when_borned+b.gen_stats_graph[key]/b.ratio_when_borned)*0.5*(1+random.uniform(-0.2,0.2))*cha.ratio_when_borned,0.01)
        elif key in ['color_bot','soft_bot','nerf_ratio','bad_hungry','bad_thirsty']:#enlagrge
            cha.gen_stats_graph[key]=max((a.gen_stats_graph[key]*a.ratio_when_borned+b.gen_stats_graph[key]*b.ratio_when_borned)*0.5*(1+random.uniform(-0.2,0.2))/cha.ratio_when_borned,0.01)
        else:
            cha.gen_stats_graph[key]=max((a.gen_stats_graph[key]+b.gen_stats_graph[key])*0.5*(1+random.uniform(-0.2,0.2)),0.01)
        if key=='nerf_ratio':
            cha.gen_stats_graph[key]=min(cha.gen_stats_graph[key],0.99) 
    for i in range(len(cha.pie_gen_stats)):
        key=list(cha.pie_gen_stats)[i]
        if key in []:#nerf
            cha.pie_gen_stats[key]=max((a.pie_gen_stats[key]/a.ratio_when_borned+b.pie_gen_stats[key]/b.ratio_when_borned)*0.5*(1+random.uniform(-0.5,0.5))*cha.ratio_when_borned,0.01)
        elif key in []:#enlagrge
            cha.pie_gen_stats[key]=max((a.pie_gen_stats[key]*a.ratio_when_borned+b.pie_gen_stats[key]*b.ratio_when_borned)*0.5*(1+random.uniform(-0.5,0.5))/cha.ratio_when_borned,0.01)
        elif key=='birth_age_position':
            cha.pie_gen_stats[key]=cha.gen_stats_graph['birth_age']/cha.gen_stats_graph['life_span']
        else:
            cha.pie_gen_stats[key]=max((a.pie_gen_stats[key]+b.pie_gen_stats[key])*0.5*(1+random.uniform(-0.5,0.5)),0.01)
    
    cha.gen_stats_graph['persistence']=max(cha.gen_stats_graph['persistence'],0.5)
    cha.gen_stats_graph['view']=max(cha.gen_stats_graph['view'],cha.w)
    cha.gen_stats_graph['soft_top']=max(cha.gen_stats_graph['soft_top'],cha.gen_stats_graph['soft_bot'])
    cha.gen_stats_graph['color_top']=max(cha.gen_stats_graph['color_top'],cha.gen_stats_graph['color_bot'])
    cha.gen_stats_graph['depth_feel']=min(cha.gen_stats_graph['depth_feel'],0.99)
    cha.gen_stats_graph['feel_hungry']=min(cha.gen_stats_graph['feel_full_food']-0.5,cha.gen_stats_graph['feel_hungry'])
    cha.gen_stats_graph['feel_thirsty']=min(cha.gen_stats_graph['feel_full_water']-0.5,cha.gen_stats_graph['feel_thirsty'])
    cha.gen_stats_graph['bad_hungry']=min(cha.gen_stats_graph['bad_hungry'],cha.gen_stats_graph['feel_hungry'])
    cha.gen_stats_graph['bad_thirsty']=min(cha.gen_stats_graph['bad_thirsty'],cha.gen_stats_graph['feel_thirsty'])
    cha.gen_stats_graph['birth_cost']=min(cha.gen_stats_graph['birth_cost'],cha.gen_stats_graph['feel_hungry'],cha.gen_stats_graph['feel_thirsty'])
    
    
    cha.food=(a.gen_stats_graph['birth_cost']+b.gen_stats_graph['birth_cost'])
    cha.water=(a.gen_stats_graph['birth_cost']+b.gen_stats_graph['birth_cost'])
    #energy cost
    cha.set_up()
    
        
    cha.speed=cha.gen_stats_graph['normal_speed']
    cha.rect=pygame.Rect(cha.pos.x,cha.pos.y,cha.w,cha.w)
    cha.view_rect=pygame.Rect(cha.pos.x+cha.w/2-cha.gen_stats_graph['view']/2,cha.pos.y+cha.w/2-cha.gen_stats_graph['view']/2,cha.gen_stats_graph['view'],cha.gen_stats_graph['view'])

def environment(msto,dt):
    for i in msto.foods:
        i.old(dt)
        if i.time>=i.use_limit:
            msto.foods.remove(i)
            msto.old_foods.append(Old_food(i.pos))
    water_routine(msto,dt)
    refill_water(msto,dt)
def refill_water(msto,dt):
    for i in msto.waters:
        i.store+=dt*msto.en.wet
        if i.store>i.w*i.h*0.001:
            i.store=i.w*i.h*0.001
def water_routine(msto,dt):
    if msto.en.rain:
        msto.en.wet+=msto.en.wet_ratio*dt*0.01
    else:    
        msto.en.wet-=dt/msto.en.max_wet
    if msto.en.wet<0: msto.en.wet=0
    msto.en.water_time+=dt
    if msto.en.rain:
        if msto.en.water_time>=msto.en.rain_long:
            msto.en.rain=False
            msto.en.water_time=0
            msto.en.water_routine*=(1+random.uniform(-0.1,0.1))
    else:
        if msto.en.water_time>=msto.en.water_routine:
            msto.en.rain=True
            msto.en.re_new_water=False
            msto.en.water_time=0
            msto.en.rain_long*=(1+random.uniform(-0.1,0.1))
            msto.en.wet_ratio=(msto.en.max_wet-msto.en.wet)/msto.en.rain_long
            shift_water(msto)
def shift_water(msto):
    msto.waters=[]
    msto.en.waters_in_area*=(1+random.uniform(-0.01,0.01))
    born_water(msto,1400*700*msto.en.waters_in_area)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        