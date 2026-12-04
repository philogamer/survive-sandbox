import pygame
import random
import math
import function as fun

pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1400,700))
transparentscreen=pygame.Surface((1400,700), pygame.SRCALPHA)
pygame.display.set_caption('survive test')
clock=pygame.time.Clock()

running=True

while running:
    dt=clock.tick(60)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False


    
    
    
    
    pygame.display.update()
    
    

pygame.quit()