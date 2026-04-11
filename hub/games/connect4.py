from game import Boardgame
import numpy as np
import pygame
import time
from pygame.locals import *
#colours 
Blue=(0,0,255)
Black=(0,0,0)
White=(255,255,255)
Red=(255,0,0)

#assign colours
fill_colour=
rect=
rect_outline=
lines=
circle_outline=
p1_colour=
p2_colour=
p0_colour=
#design attributes
radius=
windowsize=
gamesize=

#defining child class for specific game
class Connectfour(BoardGame):
    #edit __init__
    def __init__(self,p1,p2):
        super().__init__(self,p1,p2,7,7,"ConnectFour")
        self.cell_size=100
        self.running=True 
    def move(self,pos):
        pass
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        #size tuple to be declared
        pygame.draw.rect(display,rect,(topleft[0],topleft[1],boardsize[0],boardsize[1]))
        for r in range(7):
            for c in range(7):
                pygame.draw.circle(display,p0_colour,centerpos(r,c),radius)
                #implement centerpos returns a tuple that has center position
        while(self.running):
            for event in pygame.event.get():
                if event.type==QUIT:
                    pygame.quit()
                elif self.running and event.type==pygame.MOUSEBUTTONDOWN:
                    mousepos=event.pos
                    colno= #todo supposed to find the col that is clicked on 
                
    






