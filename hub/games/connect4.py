import datetime
from termios import CQUIT

from game import BoardGame
import numpy as np
import pygame
import time
from pygame.locals import *
import os

#define design attributes
Blue=np.array([0,0,255])
Black=np.array([0,0,0])
White=np.array([255,255,255])
Red=np.array([255,0,0])
Yellow=np.array([255,255,0])
Green=np.array([0,255,0])


#assign design attributes
fill_colour=Blue
rect=Green*0.5
rect_outline= Yellow
lines= Black
circle_outline= Yellow
p1_colour=Red
p2_colour=Blue
p0_colour=Black
cell_size=100
radius=40
windowsize=(700,700)
gamesize=700
topleft=(0,0)
boardsize=(gamesize,gamesize)

#finding the colno for a mouse click
def colno(mousepos):
    x=mousepos[0]
    col=(x-topleft[0])//cell_size #find the column number that is clicked on
    if col < 0 or col >= 7: #if clicked outisde board (cannot happen right now but might if i try to make the game full screen)
        return None
    return int(col)

def centerpos(row,col): #will use this for colouring the circles 
    x=topleft[0]+col*cell_size+cell_size//2 
    y=topleft[1]+row*cell_size+cell_size//2
    return (x,y)

class Connect4(BoardGame): #children class 
    def __init__(self,p1,p2): 
        super().__init__(p1,p2,7,7,"ConnectFour")
        self.cell_size=cell_size
        self.running=True

    def firstempty(self,colno):
        col = self.board[:,colno]
        if np.where(col==0)[0].size==0: #check if there is empty cell
            return 
        index=np.where(col==0)[0][-1] #find first empty cell from the bottom
        return index
    def move(self,colno,display): #gets triggered if player clicks on the board
        if colno is None: #illegal click
            pass
        index = self.firstempty(colno)
        self.board[index][colno]=self.turn #fill the board with the player's move
        pygame.draw.circle(display, p1_colour if self.turn==1 else p2_colour,centerpos(index,colno),radius) #update board display
        pygame.display.update()
        return

    def won(self, display, r1, c1, r2, c2): #this function is called when someone wins used to draw winning line and win action (will call leaderboard.sh here later)
        start_pos = centerpos(r1, c1) #start of winning line
        end_pos = centerpos(r2, c2) #end of winning line
        pygame.draw.line(display, White, start_pos, end_pos, 10) 
        
        winner_name = self.p1 if self.turn == 1 else self.p2 
        loser_name = self.p2 if self.turn == 1 else self.p1
        self.winner = self.turn
        self.running = False
        
        font = pygame.font.SysFont(None, 70)
        text = font.render(f"{winner_name} wins!", True, White, Black)
        text_rect = text.get_rect(center=(windowsize[0]//2, windowsize[1]//2))
        display.blit(text, text_rect)
        pygame.display.update()
        #udpate history.csv file 
        with open('history.csv', 'a') as f:
            f.write(f"{winner_name},{loser_name},{self.game_name},{datetime.date.today()}\n")
        # run the bash script first
        time.sleep(3)
        os.system('bash hub/leaderboard.sh ConnectFour') #call the leaderboard script 
        # we need to tell python to look one folder up for plot.py
        import sys
        sys.path.append("..") # this says "look in the parent folder too"
        
        try:
            import plot
            plot.show_stats()
        except:
            print("could not find or run plot.py")
        return winner_name

    def check_win(self, display):
        b=np.array(self.board)==self.turn  
        
        winmatrix=b[:,0:4] & b[:,1:5] & b[:,2:6] & b[:,3:7] 
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0], c[0]+3)
            
        winmatrix=b[0:4,:] & b[1:5,:] & b[2:6,:] & b[3:7,:]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+3, c[0])
            
        winmatrix=b[0:4,0:4] & b[1:5,1:5] & b[2:6,2:6] & b[3:7,3:7]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+3, c[0]+3)
            
        winmatrix=b[3:7,0:4] & b[2:6,1:5] & b[1:5,2:6] & b[0:4,3:7]
        if winmatrix.any(): 
            r, c = np.where(winmatrix)
            return self.won(display, r[0]+3, c[0], r[0], c[0]+3)
            
        self.switch_turn()  
        return None 
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        
                
        while(self.running):
            # 1. Clear the screen and redraw the background/board every frame (so that we can redraw the hovering circle and winning line without leaving trails)
            display.fill(Black)
            pygame.draw.rect(display,rect,(topleft[0],topleft[1],boardsize[0],boardsize[1]))
            
            # Redraw the circles based on the current board state
            for r in range(7):
                for c in range(7):
                    # Check board state to decide color
                    if self.board[r][c] == 1:
                        color = p1_colour
                    elif self.board[r][c] == 2:
                        color = p2_colour
                    else:
                        color = p0_colour
                    pygame.draw.circle(display, color, centerpos(r, c), radius)

            # 2. Handle the hovering logic
            mouse_pos = pygame.mouse.get_pos()
            c = colno(mouse_pos)
            
            # Check if mouse is within board bounds
            if c is not None and 0 <= c < 7:
                r = self.firstempty(c) # Passed 'c' instead of 'mouse_pos'
                if r is not None: # Only draw if the column isn't full
                    pygame.draw.circle(display, (list(p1_colour*0.8) if self.turn==1 else list(p2_colour*0.8)), centerpos(r, c), radius // 2)

            # 3. Event handling
            for event in pygame.event.get():
                if event.type== CQUIT:
                    self.running = False
                    pygame.quit()
                    return
                elif self.running and event.type==pygame.MOUSEBUTTONDOWN:
                    mousepos=event.pos
                    clicked_col = colno(mousepos)
                    if clicked_col is not None:
                        # Only move if the column isn't full
                        if self.firstempty(clicked_col) is not None:
                            self.move(clicked_col,display)
                            self.check_win(display)
            
            pygame.display.update()