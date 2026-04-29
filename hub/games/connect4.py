import datetime
from game import BoardGame
import numpy as np
import pygame
import time
from pygame.locals import *
import os

#define design attributes
Neon=np.array([57,255,20])
Blue=np.array([0,0,255])
Black=np.array([0,0,0])
White=np.array([255,255,255])
Red=np.array([255,0,0])
Yellow=np.array([255,255,0])
Green=np.array([0,255,0])
DarkRed=np.array([139,0,0])
DarkBlue=np.array([0,0,139])
DarkGray=np.array([50,50,50])

#assign design attributes
fill_colour=Blue
rect=Green*0.5
rect_outline= Yellow
lines= Black
circle_outline= Yellow
p1_colour=Red
p2_colour=Blue
p0_colour=Black
windowsize=(1200,600) 
gamesize=windowsize[0]/3
cell_size=gamesize//7
radius = cell_size//2-5
# Window made bigger (1000,700) for background image
# Centering the board in the larger window
# (1000-700)//2 = 150 offset from left; 150 offset from top
topleft=(windowsize[0]/4.5,windowsize[1]-25-gamesize) 
boardsize=(gamesize,gamesize)

#finding the colno for a mouse click
def colno(mousepos):
    x=mousepos[0]
    col=(x-topleft[0])//cell_size #find the column number that is clicked on
    if col < 0 or col >= 7: #if clicked outisde board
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
        self.last_move = None 
        self.undo_rect = pygame.Rect( 80, windowsize[1] - 80, 140, 50) #box for undo button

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
        self.last_move = (index, colno) 
        pygame.draw.circle(display, p1_colour if self.turn==1 else p2_colour,centerpos(index,colno),radius) #update board display
        pygame.display.update()
        return

    def undo(self):
        if self.last_move:
            r, c = self.last_move 
            self.board[r][c] = 0 #unmark board position
            self.switch_turn() 
            self.last_move = None #ensure no multiple undos

    def won(self, display, r1, c1, r2, c2): #this function is called when someone wins used to draw winning line and win action (will call leaderboard.sh here later)
        start_pos = centerpos(r1, c1) #start of winning line
        end_pos = centerpos(r2, c2) #end of winning line
        pygame.draw.line(display, White, start_pos, end_pos, 10) 
        
       
        self.winner = self.turn
        self.running = False
<<<<<<< HEAD
=======
        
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
>>>>>>> 7261e3c7aea9d040d8dc3acb8391863af01f88cc

        super().won(display, r1, c1, r2, c2) #common win actions like updating leaderboard and showing win message
    def check_win(self, display):
        b=np.array(self.board)==self.turn  
        
        #horizontal
        winmatrix=b[:,0:4] & b[:,1:5] & b[:,2:6] & b[:,3:7] 
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0], c[0]+3)
        #vertical 
        winmatrix=b[0:4,:] & b[1:5,:] & b[2:6,:] & b[3:7,:]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+3, c[0])
        #diagonal   
        winmatrix=b[0:4,0:4] & b[1:5,1:5] & b[2:6,2:6] & b[3:7,3:7]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+3, c[0]+3)
        #anti diagonal   
        winmatrix=b[3:7,0:4] & b[2:6,1:5] & b[1:5,2:6] & b[0:4,3:7]
        if winmatrix.any(): 
            r, c = np.where(winmatrix)
            return self.won(display, r[0]+3, c[0], r[0], c[0]+3)
            
        self.switch_turn()  
        return None 
        
    def gameloop(self):
        display = pygame.display.set_mode(windowsize) #set display 
        pygame.display.set_caption("Connect Four")
        if(os.path.exists('hub/background.jpg')): #background image if exists
            bg_img = pygame.image.load('hub/background.jpg')
            bg_img = pygame.transform.scale(bg_img, windowsize)
        
        title_font = pygame.font.SysFont("georgia", 60, bold=True)
        turn_font = pygame.font.SysFont("georgia", 40, italic=True)
        button_font = pygame.font.SysFont("arial", 25, bold=True)
                
        while(self.running):
            # 1. Clear screen with background image or solid color
            if bg_img:
                display.blit(bg_img, (0,0))
            else:
                display.fill(Black)
            
            #game title 
            game_title = title_font.render("CONNECT FOUR", True, DarkBlue)
            display.blit(game_title, (windowsize[0]//2 - game_title.get_width()//2, 30))
            
            current_player = self.p1 if self.turn == 1 else self.p2
            turn_text = turn_font.render(f"Current Turn: {current_player}", True, DarkGray)
            display.blit(turn_text, (windowsize[0]//2 - turn_text.get_width()//2, 100))

            pygame.draw.rect(display, DarkGray, self.undo_rect)
            undo_text = button_font.render("UNDO", True, White)
            text_rect = undo_text.get_rect(center=self.undo_rect.center)
            display.blit(undo_text, text_rect)

            # Draw the game board rectangle
            pygame.draw.rect(display,rect,(topleft[0],topleft[1],boardsize[0],boardsize[1]))
            
            # Redraw the circles based on the current board state
            for r in range(7):
                for c in range(7):
                    if self.board[r][c] == 1:
                        color = p1_colour
                    elif self.board[r][c] == 2:
                        color = p2_colour
                    else:
                        color = p0_colour
                    pygame.draw.circle(display, color, centerpos(r, c), radius)

            # Handle the hovering logic
            mouse_pos = pygame.mouse.get_pos()
            c = colno(mouse_pos)
            
            if c is not None and 0 <= c < 7:
                r = self.firstempty(c) 
                if r is not None: 
                    pygame.draw.circle(display, (list(p1_colour*0.8) if self.turn==1 else list(p2_colour*0.8)), centerpos(r, c), radius // 2)

            # Event handling
            for event in pygame.event.get():
                if event.type == QUIT: 
                    self.running = False
                    pygame.quit()
                    return
                elif self.running and event.type==pygame.MOUSEBUTTONDOWN:
                    mousepos=event.pos
                    if self.undo_rect.collidepoint(mousepos):
                        self.undo()
                    else:
                        clicked_col = colno(mousepos)
                        if clicked_col is not None:
                            if self.firstempty(clicked_col) is not None:
                                self.move(clicked_col,display)
                                self.check_win(display)
            
            pygame.display.update()