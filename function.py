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