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
    def move(self,colno,display):
        col=self.board[:,colno]
        try:
            index = col.index(0)
            col[index]=self.turn
            self.board[index,colno]=self.turn
            player_circle = pygame.draw.circle(display, p1_colour if self.turn==1 else p2_colour,centerpos(index,colno),radius)
            pygame.display.update()
            self.switch_turn()
        except ValueError:
            pass #no zero was found player move not changed

    def check_win(self):
        #check horizontal
        b=np.array(self.board)==self.turn
        winmatrix=b[:,0:4] & b[:,1:5] & b[:,2:6] & b[:,3:7]
        if winmatrix.any():
            self.winner=self.turn
            self.running=False
            return self.p1 if self.turn==1 else self.p2
        #check vertical
        winmatrix=b[0:4,:] & b[1:5,:] & b[2:6,:] & b[3:7,:]
        if winmatrix.any():
            self.winner=self.turn
            self.running=False
            return self.p1 if self.turn==1 else self.p2
        #check diagonals
        winmatrix=b[0:4,0:4] & b[1:5,1:5] & b[2:6,2:6] & b[3:7,3:7]
        if winmatrix.any():
            self.winner=self.turn
            self.running=False
            return self.p1 if self.turn==1 else self.p2
        #check anti diagonals
        winmatrix=b[3:7,0:4] & b[2:6,1:5] & b[1:5,2:6] & b[0:4,3:7]
        if winmatrix.any(): 
            self.winner=self.turn
            self.running=False
            return self.p1 if self.turn==1 else self.p2
        return None 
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
                    self.move(colno,display)
                    self.check_win()
                    
