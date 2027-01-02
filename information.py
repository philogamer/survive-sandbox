import pygame
import random
import math
pygame.init()
pygame.mixer.init()
pygame.font.init()
from link_assets import resource_path
screen=pygame.display.set_mode((1400,700))
transparentscreen=pygame.Surface((1400,700), pygame.SRCALPHA)
settingscreen=pygame.Surface((1400,700), pygame.SRCALPHA)

class Constore:
    def __init__(self):
        self.new=True        
class Mapstore:
    def __init__(self):
        #sense test
        self.food_test=Food(pygame.Vector2(0,0))
        self.old_food_test=Old_food(pygame.Vector2(0,0))
        self.water_test=Water(pygame.Vector2(0,0),0,0)
        
        self.stc=Store_for_chart()
        #chart
        self.pie=Pie()
        self.info=Info()
        self.bar=Bar()
        
        self.en=Environment()
        self.screen_color=(184, 169, 138)
        self.characters=[]
        self.waters=[]
        self.foods=[]
        self.old_foods=[]
        
        self.routine=5
        self.setting_button=None
        self.choose_buttons=[]
        self.graph_buttons=[]
        self.pie_buttons=[]
        self.bar_buttons=[]
        self.setting_on=False
class Environment:
    def __init__(self):
        
        self.wet=1
        self.max_wet=80
        self.water_routine=120
        self.water_time=0
        self.rain=False
        self.rain_long=2
        self.wet_ratio=0
        self.waters_in_area=0.1
class Store_for_chart:
    def __init__(self):
        self.store={
            #death
            'old':0,
            'hungry':0,
            'thirsty':0,
            'drown':0,
            'blood_loss':0,
            'dead_sum':0,
        }
class Bar:
    def __init__(self):
        self.moment_store={
            'state':{
                'rest':{'percent':0.15,'script':'rest','rect':(0,0,1,1)},
                'explore':{'percent':0.85,'script':'explore','rect':(0,0,1,1)},
                'thirsty':{'percent':0.85,'script':'thirsty','rect':(0,0,1,1)},
                'hungry':{'percent':0.85,'script':'hungry','rect':(0,0,1,1)},
                'born':{'percent':0.85,'script':'in heat','rect':(0,0,1,1)},
            },
            'dead_reason':{
                'old':{'value':0,'percent':0.15,'script':'old','rect':(0,0,1,1)},
                'hungry':{'value':0,'percent':0.85,'script':'hungry','rect':(0,0,1,1)},
                'thirsty':{'value':0,'percent':0.85,'script':'thirsty','rect':(0,0,1,1)},
                'drown':{'value':0,'percent':0.85,'script':'drowning','rect':(0,0,1,1)},
                'blood_loss':{'value':0,'percent':0.85,'script':'blood loss','rect':(0,0,1,1)},
            },
        }
class Pie:
    def __init__(self):
        self.moment_store={
            'thirst_and_hun_gene':{
                'thirst_gene':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'prefer water'},
                'hunger_gene':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'prefer food'},
            },
            'birth_age_position':{
                'young':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'young'},
                'fit':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'fit'},
                'old':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'old'},
            },
            'state':{
                'rest':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'rest'},
                'explore':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'explore'},
                'thirsty':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'thirsty'},
                'hungry':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'hungry'},
                'born':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'in heat'},
            },
            'energy_structure':{
                'view_cost':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'view'},
                'speed_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'speed'},
                'memory_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'memory'},
                'instant_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'instant'},
                'think_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'think'},
                'height_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'height'},
                'breath_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'breath hold'},
                'focus_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'concentration'},
                'soft_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'touch:softness'},
                'depth_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'touch:depth'},
                'color_cost':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'vision:color'},
            },
            'age_structure':{
                'young':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'young'},
                'adult':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'adult'},
                'old':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'old'},
            },
            'dead_reason':{
                'old':{'percent':0.15,'pos1':(0,0),'pos2':(0,0),'script':'old'},
                'hungry':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'hungry'},
                'thirsty':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'thirsty'},
                'drown':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'drowning'},
                'blood_loss':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'blood loss'},
                'none':{'percent':0.85,'pos1':(0,0),'pos2':(0,0),'script':'no death yet'},
            },
        }
             
class Info:
    def __init__(self):
        self.moment_store={
            #sense
            'view': 0, 
            'color':0,
            'color_bot':0,
            'color_top':0,
            
            'soft':0,
            'soft_bot':0,
            'soft_top':0,
            'depth_feel':0,
            'depth_scare':0,
            
            #speed
            'run_speed':0,
            'normal_speed': 0,
            'nerf_ratio': 0,
            
            #durability
            'breath_hold':0,
            'recovery':0,
            'focus':0,
            'careful':0,
            
            #size
            'height':0,
            
            #mind
            'persistence':0,
            'memory_capacity':0,
            'memory_long':0,  
            'danger_memory_capacity':0,
            'danger_memory_long':0,
            'ignore_capacity':0,
            'ignore_long':0,
            'think_range':0,
            'curious_start':0,
            'curious_long':0,        
            
            #duration
            'life_span':0,
            'birth_age':0,
            'birth_cooldown':0,
            
            #feel
            'feel_full_food':0,
            'feel_full_water':0,
            'bad_hungry':0,
            'bad_thirsty':0,
            'feel_hungry':0,
            'feel_thirsty':0,
            
            #energy cost
            'normal_food_cost':0,
            'normal_water_cost':0,
            'ratio_move_cost':0,

            'birth_cost':0,
            
            'age':0,          
            'number':0,
        }
        self.list_store={
            #sense
            'view': [], 
            'color':[],
            'color_bot':[],
            'color_top':[],
            
            'soft':[],
            'soft_bot':[],
            'soft_top':[],
            'depth_feel':[],
            'depth_scare':[],
            
            #speed
            'run_speed':[],
            'normal_speed': [],
            'nerf_ratio': [],
            
            #durability
            'breath_hold':[],
            'recovery':[],
            'focus':[],
            'careful':[],
            
            #size
            'height':[],

            #mind
            'persistence':[],
            'memory_capacity':[],
            'memory_long':[],
            'danger_memory_capacity':[],
            'danger_memory_long':[],
            'ignore_capacity':[],
            'ignore_long':[],
            'think_range':[],
            'curious_start':[],
            'curious_long':[],         
            
            #duration
            'life_span':[],
            'birth_age':[],
            'birth_cooldown':[],
            
            #feel
            'feel_full_food':[],
            'feel_full_water':[],
            'bad_hungry':[],
            'bad_thirsty':[],
            'feel_hungry':[],
            'feel_thirsty':[],
            
            #energy cost
            'normal_food_cost':[],
            'normal_water_cost':[],
            'ratio_move_cost':[],

            'birth_cost':[],  
            
            'age':[],            
            'number':[],
        }

class Character:
    def __init__(self,pos,later_pos):
        #setup
        self.w=30
        self.img=resource_path('assets/character.png')
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        mid=pygame.Vector2(550,100)
        self.x=pos%10*(self.w+10)+mid.x
        self.y=(pos-pos%10)/10*(self.w+10)+mid.y
        if later_pos!=pygame.Vector2(-1,-1):
            self.x=later_pos.x
            self.y=later_pos.y
        self.pos=pygame.Vector2(self.x-self.w/2,self.y-self.w/2)
        self.sense={
            'check_range':['color','soft'],
            'color_list':[],#store range know
            'soft_list':[],#store range know
            'food':{
                'color':[],
                'soft':[],
                },
            'old_food':{
                'color':[],
                'soft':[],
                },
            'water':{
                'color':[],
                'soft':[],
                },
            'character':{
                'color':[],
                'soft':[],
                },
        }
        self.physical={
            'soft':50,
            'color':90,
        }
        self.bar_stats={
            'state':'none',
        }
        self.bar_gen_stats={
                       
        }
        self.pie_stats={            
            #energy_structure
            'view_cost':0,
            'speed_cost':0,
            'memory_cost':0,
            'instant_cost':0,
            'think_cost':0,
            'height_cost':0,
            'breath_cost':0,
            'focus_cost':0,
            'soft_cost':0,
            'depth_cost':0,
            'color_cost':0,
        }
        self.pie_gen_stats={  
            #not really gen
            'age':0,
                
            #decision
            'thirst_weight':random.uniform(0.8,1.2),
            
            #duration
            'birth_age_position':45/120,
        }
        
        self.gen_stats_graph={
            #sense
            
            #vision
            'view': 60,
            'color':0.75,
            'color_bot':1,
            'color_top':100,
            
            #touch
            'soft':0.67,
            'soft_bot':1,
            'soft_top':100,
            'depth_feel':0.8,
            'depth_scare':1/3,
            
            #speed
            'run_speed': 300,
            'normal_speed': 100,
            'nerf_ratio': 0.7,
            
            #durability
            'breath_hold':3,
            'recovery':0.05,
            'focus':1,
            'careful':0,#not really gen
            
            #size
            'height':15,
            
            #mind
            'persistence':5,
            'memory_capacity':6,
            'memory_long':120,
            'danger_memory_capacity':6,
            'danger_memory_long':120,
            'ignore_capacity':6,
            'ignore_long':10,
            'think_range':3,
            'curious_start':0.5,
            'curious_long':3,
            
            #duration
            'life_span':120,
            'birth_age':45,
            'birth_cooldown':3,
            
            #feel
            'feel_full_food':5,
            'feel_full_water':4,
            'bad_hungry':1,
            'bad_thirsty':0.5,
            'feel_hungry':3,
            'feel_thirsty':2,
            
            #energy cost
            'normal_food_cost':0.1,
            'normal_water_cost':0.05,
            'ratio_move_cost':1.5,
            
            'birth_cost':1.5,
        }
        
        self.timer={
            'birth':0,
            'memory':[],
            'danger_memory':[],
            'nothing_to_do':0,
            'explore':0,
        }
        
        #sense
        self.vision_dic={
            'check_range':['color'],
            
            'color':[],#example [[class_child,['water','food','character'#guess type depend on soft]]]
            'color_list':[],#store range know
            
        }
        self.touch_dic={
            'check_range':['soft'],
            
            'soft':[],#example [[class_child,['water','food','character'#guess type depend on soft]]]
            'soft_list':[],#store range know
            
            'depth':[0],
        }
        #in-game change
        self.target=[]
        self.cannot_target=[]
        
        #born
        self.ratio_when_borned=1
        
        #mind
        self.search_time=0
        self.memory=[]
        self.wait_danger_memory=[]
        self.danger_memory=[]
        self.ignore={
            'check_type':'food',
            'list':[], 
            'time':[],
        }
        self.back=False
        
        #energy cost
        self.gen_stats_graph['normal_food_cost']=0
        self.gen_stats_graph['normal_water_cost']=0
        self.gen_stats_graph['ratio_move_cost']=0
        
        #decision
        self.direction=pygame.Vector2(0,0)
        self.decided=False

        #action
        self.eating=False
        self.drinking=False
        
        #state
        self.blood=1
        self.food=3
        self.water=3
        self.age=0
        self.speed=self.gen_stats_graph['normal_speed']
        self.breath=0
        
        #setup
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.view_rect=pygame.Rect(self.pos.x+self.w/2-self.gen_stats_graph['view']/2,self.pos.y+self.w/2-self.gen_stats_graph['view']/2,self.gen_stats_graph['view'],self.gen_stats_graph['view'])
    
    def set_up(self):
        dic=self.gen_stats_graph
        ratio=self.ratio_when_borned
        pie_dic=self.pie_stats
        base=((dic['view']**2)/(60**2)/ratio
                +(dic['normal_speed']+dic['run_speed'])/1600
                +(round(dic['memory_capacity'])*dic['memory_long']+round(dic['danger_memory_capacity'])*dic['danger_memory_long'])/2400
                +round(dic['ignore_capacity'])*dic['ignore_long']/150
                +round(dic['think_range'])*0.05
                +0.4*(dic['height']/15)**2/ratio
                +0.2*(dic['breath_hold']/3)**1.5/ratio**0.5
                +0.3*dic['focus']**2/ratio
                +3.5*dic['soft']**2/ratio*((dic['soft_top']-dic['soft_bot'])/99)
                +1.5*dic['depth_feel']**2/ratio
                +1.5*dic['color']**2/ratio*((dic['color_top']-dic['color_bot'])/99))/ratio*0.00146
        divide=base*ratio/0.00146
        dic['normal_food_cost']=base*2
        dic['normal_water_cost']=base
        
        pie_dic['view_cost']=(dic['view']**2)/(60**2)/ratio/divide
        pie_dic['speed_cost']=(dic['normal_speed']+dic['run_speed'])/1600/divide
        pie_dic['memory_cost']=(round(dic['memory_capacity'])*dic['memory_long']+round(dic['danger_memory_capacity'])*dic['danger_memory_long'])/2400/divide
        pie_dic['instant_cost']=round(dic['ignore_capacity'])*dic['ignore_long']/150/divide
        pie_dic['think_cost']=round(dic['think_range'])*0.05/divide
        pie_dic['height_cost']=0.4*(dic['height']/15)**2/ratio/divide
        pie_dic['breath_cost']=0.2*(dic['breath_hold']/3)**1.5/ratio**0.5/divide
        pie_dic['focus_cost']=0.3*dic['focus']**2/ratio/divide
        pie_dic['soft_cost']=3.5*dic['soft']**2/ratio*((dic['soft_top']-dic['soft_bot'])/99)/divide
        pie_dic['depth_cost']=1.5*dic['depth_feel']**2/ratio/divide
        pie_dic['color_cost']=1.5*dic['color']**2/ratio*((dic['color_top']-dic['color_bot'])/99)/divide
        
        dic['careful']=dic['focus']/(dic['focus']+dic['height']/15)
        
    def draw(self):
        screen.blit(self.img,self.pos)
        #pygame.draw.rect(screen,(255,0,0),self.rect,1)
        #pygame.draw.rect(screen,(255,0,0),self.view_rect,1)
    def update(self):
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.view_rect=pygame.Rect(self.pos.x+self.w/2-self.gen_stats_graph['view']/2,self.pos.y+self.w/2-self.gen_stats_graph['view']/2,self.gen_stats_graph['view'],self.gen_stats_graph['view'])
    def move(self,dt):
        velocity=self.speed*self.direction
        self.pos+=velocity*dt
        self.update()
        

class Water:
    def __init__(self,pos,width,height):
        self.w=width
        self.h=height
        self.img=resource_path('assets/water.png')
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.h))
        self.pos=pos
        self.center=pos+pygame.Vector2(self.w/2,self.h/2)
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.h)
        self.max_store=self.w*self.h*0.001
        self.store=self.max_store
        self.deep_center=pygame.Vector2(random.uniform(10,self.w),random.uniform(10,self.h))
        self.screen=pygame.Surface((self.w,self.h),pygame.SRCALPHA)
        self.physical={
            'soft':80,
            'color':60,
        }
    def draw(self,screen_color):
        screen.blit(self.img,self.pos)
        a=math.sqrt(self.w**2+self.h**2)
        check=a
        light=self.store/self.max_store
        ratio=200*light/a
        ratio_2=20/light/a
        if light>=0.6:
            for i in range(round(a+1)):
                pygame.draw.circle(self.screen,(0,0,0,i*ratio),self.deep_center,(check-i))
        else:
            for i in range(round(a+1)):
                pygame.draw.circle(self.screen,(screen_color[0],screen_color[1],screen_color[2],(255-min(i*ratio_2,255))),self.deep_center,(check-i))
        screen.blit(self.screen,self.pos)

class Food:
    def __init__(self,pos):
        self.w=30
        self.img=resource_path('assets/food.png')
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        self.pos=pos
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.physical={
            'soft':25,
            'color':10,
        }
        self.use_limit=60
        self.time=0
    def draw(self):
        screen.blit(self.img,self.pos)
    def old(self,dt):
        self.time+=dt
class Old_food:
    def __init__(self,pos):
        self.w=30
        self.img=resource_path('assets/old_food.png')
        self.img=pygame.image.load(self.img).convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.w,self.w))
        self.pos=pos
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.physical={
            'soft':40,
            'color':30,
        }
        self.use_limit=60
        self.time=0
    def draw(self):
        screen.blit(self.img,self.pos)
    
class Button:
    def __init__(self,pos):
        self.pos=pos
        self.w=30
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        self.click_duration=0.5
    def draw(self,on):
        self.rect=pygame.Rect(self.pos.x,self.pos.y,self.w,self.w)
        pygame.draw.ellipse(screen,(80,255,140),self.rect,3)
        if on: pygame.draw.circle(screen,(80,255,140),self.pos+pygame.Vector2(self.w/2,self.w/2),self.w/2-5)

type_info={
    'graph':{'on':True,'script':'line graph'},
    'bar':{'on':False,'script':'bar chart'},
    'pie':{'on':False,'script':'pie chart'},
}
show_bar_info={
    'state':{'on':True,'script':'present state','key_link':'state'},
    'dead_reason':{'on':False,'script':'number of death by','part':['old','hungry','thirsty','drown','blood_loss'],'sum':'dead_sum'},
}
show_pie_info={
    'thirst_and_hun_gene':{'on':True,'script':'prefer in gene','key_link':'thirst_weight','threshold':[1]},
    'birth_age_position':{'on':False,'script':'reproductive age range','key_link':'birth_age_position','threshold':[0.3,0.45]},
    'energy_structure':{'on':False,'script':'energy distribution'},
    'age_structure':{'on':False,'script':'age distribution','key_link':'age','threshold':[0.3,0.45]},
    'dead_reason':{'on':False,'script':'cause of death','part':['old','hungry','thirsty','drown','blood_loss'],'sum':'dead_sum'},
}   
show_graph_info={
    #sense
    'view':{'on':False,'script':'view range'},
    'color':{'on':False,'script':'color sensitive'},
    'color_bot':{'on':False,'script':'color lowest sense'},
    'color_top':{'on':False,'script':'color highest sense'}, 
            
    'soft':{'on':False,'script':'soft sensitive'},
    'soft_bot':{'on':False,'script':'soft lowest sense'},
    'soft_top':{'on':False,'script':'soft highest sense'}, 
    'depth_feel':{'on':False,'script':'depth sensitive'},
    'depth_scare':{'on':False,'script':'scare of depth change'},
            
    #speed
    'run_speed':{'on':False,'script':'speed when see target'},
    'normal_speed':{'on':True,'script':'normal move speed'},
    'nerf_ratio':{'on':False,'script':'slow down ratio'},
            
    #durability
    'breath_hold':{'on':False,'script':'breath-holding time'},
    'recovery':{'on':False,'script':'recovery speed'},
    'focus':{'on':False,'script':'concentration'},
    'careful':{'on':False,'script':'careful'},
            
    #size
    'height':{'on':False,'script':'height'},
    
    #mind
    'persistence':{'on':False,'script':'persistence in moving'},    
    'memory_capacity':{'on':False,'script':'memory capacity'},
    'memory_long':{'on':False,'script':'remember period'},
    'danger_memory_capacity':{'on':False,'script':'risk memory capacity'},
    'danger_memory_long':{'on':False,'script':'risk remember period'},
    'ignore_capacity':{'on':False,'script':'instant remember capacity'},
    'ignore_long':{'on':False,'script':'instant remember period'},
    'think_range':{'on':False,'script':'processable information'},
    'curious_start':{'on':False,'script':'curious threshold'},
    'curious_long':{'on':False,'script':'duration of curiousity'},
    
    #duration
    'life_span':{'on':False,'script':'biological lifespan'},
    'birth_age':{'on':False,'script':'age can born'},
    'birth_cooldown':{'on':False,'script':'born recover time'},
    
    #feel
    'feel_full_food':{'on':False,'script':'full limit'},
    'feel_full_water':{'on':False,'script':'adequate hydration limit'},
    'bad_hungry':{'on':False,'script':'extreme hunger limit'},
    'bad_thirsty':{'on':False,'script':'extreme thirst limit'},
    'feel_hungry':{'on':False,'script':'hunger threshold'},
    'feel_thirsty':{'on':False,'script':'thirst threshold'},
    
    #energy cost
    'normal_food_cost':{'on':False,'script':'food consumption by time'},
    'normal_water_cost':{'on':False,'script':'water consumption by time'},
    'ratio_move_cost':{'on':False,'script':'consumption when moving'},
    
    'birth_cost':{'on':False,'script':'food,water give to the baby (take from parents)'},
    
    'age':{'on':False,'script':'average age'},
    'number':{'on':False,'script':'population size'},

}