import datetime
from game import BoardGame
import numpy as np
import pygame
import time
from pygame.locals import *
import os
from design_attributes import *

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
cell_size=gamesize//10
radius = cell_size//2-5
topleft=(windowsize[0]/4.5,windowsize[1]-25-gamesize) 
boardsize=(gamesize,gamesize)
#get row an dcell
def get_row_col(mousepos):
    x=mousepos[0]
    y=mousepos[1]
    col=(x-topleft[0])//cell_size
    row=(y-topleft[1])//cell_size
    if col < 0 or col >= 10 or row < 0 or row >= 10:
        return None, None
    return int(row), int(col)
#position of center of cell
def centerpos(row, col): 
    x=topleft[0]+col*cell_size+cell_size//2
    y=topleft[1]+row*cell_size+cell_size//2
    return (x, y)

class TicTacToe(BoardGame): 
    def __init__(self, p1, p2): 
        super().__init__(p1, p2, 10, 10, "TicTacToe")
        self.cell_size = cell_size
        self.running = True
        self.last_move = None # Stores only the single last move
        # Define the button area (hitbox)
        self.undo_rect = pygame.Rect( 80, windowsize[1] - 80, 140, 50)

    def move(self, row, col, display): 
        if row is None or col is None: 
            return 
        if self.board[row][col] != 0: 
            return 
        self.board[row][col] = self.turn 
        self.last_move = (row, col) # Save move coordinates

    def undo(self):
        if self.last_move:
            r, c = self.last_move
            self.board[r][c] = 0 # Clear the cell
            self.switch_turn() # Revert to previous player's turn
            self.last_move = None # Clear last move so it can only be done once

    #action after winning
    def won(self, display, r1, c1, r2, c2): 
        start_pos = centerpos(r1, c1) 
        end_pos = centerpos(r2, c2) 
        pygame.draw.line(display, White, start_pos, end_pos, 10) 
        self.winner = self.turn
        self.running = False
        super().won(display, r1, c1, r2, c2)
    
    def check_win(self, display):
        b = np.array(self.board) == self.turn  

        # Slicing the 10x10 board to check for 5 in a row
        winmatrix = b[:, 0:6] & b[:, 1:7] & b[:, 2:8] & b[:, 3:9] & b[:, 4:10]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0], c[0]+4)
        winmatrix = b[0:6, :] & b[1:7, :] & b[2:8, :] & b[3:9, :] & b[4:10, :]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+4, c[0])
        winmatrix = b[0:6, 0:6] & b[1:7, 1:7] & b[2:8, 2:8] & b[3:9, 3:9] & b[4:10, 4:10]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+4, c[0]+4)
        winmatrix = b[4:10, 0:6] & b[3:9, 1:7] & b[2:8, 2:8] & b[1:7, 3:9] & b[0:6, 4:10]
        if winmatrix.any(): 
            r, c = np.where(winmatrix)
            return self.won(display, r[0]+4, c[0], r[0], c[0]+4)
        
        # Draw check
        if not np.any(self.board == 0):
            self.running = False
            return self.draw_game(display)
        
        self.switch_turn()  
        return None
        
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        pygame.display.set_caption("Tic Tac Toe")
        if(os.path.exists('hub/background.jpg')):
            #bg image with fall back
            bg_img = pygame.image.load('hub/background.jpg')
            bg_img = pygame.transform.scale(bg_img, windowsize)
        else:
            bg_img = None
        #fonts 
        title_font = pygame.font.SysFont("georgia", 60, bold=True)
        turn_font = pygame.font.SysFont("georgia", 40, italic=True)
        button_font = pygame.font.SysFont("arial", 25, bold=True)

        while self.running:
            if bg_img:
                display.blit(bg_img, (0,0)) #bg image 
            else:
                display.fill(fill_colour)
            
            game_title = title_font.render("TIC TAC TOE", True, DarkBlue)
            display.blit(game_title, (windowsize[0]//2 - game_title.get_width()//2, 30))
            
            current_player = self.p1 if self.turn == 1 else self.p2
            turn_text = turn_font.render(f"Current Turn: {current_player}", True, DarkGray)
            display.blit(turn_text, (windowsize[0]//2 - turn_text.get_width()//2, 100))

            # Draw Undo Button
            pygame.draw.rect(display, DarkGray, self.undo_rect)
            undo_text = button_font.render("UNDO", True, White)
            # Center text in the button without overwriting the button hitbox
            text_rect = undo_text.get_rect(center=self.undo_rect.center)
            display.blit(undo_text, text_rect)

            pygame.draw.rect(display, rect, (topleft[0], topleft[1], boardsize[0], boardsize[1]))
            
            # draw grid
            for i in range(11):
                pygame.draw.line(display, lines, (topleft[0], topleft[1] + i * cell_size), (topleft[0] + boardsize[0], topleft[1] + i * cell_size), 2)
                pygame.draw.line(display, lines, (topleft[0] + i * cell_size, topleft[1]), (topleft[0] + i * cell_size, topleft[1] + boardsize[1]), 2)
            
            # Hovering Logic (Inspired by Connect4)
            m_pos = pygame.mouse.get_pos()
            hr, hc = get_row_col(m_pos)
            if hr is not None and hc is not None and self.board[hr][hc] == 0:
                h_center = centerpos(hr, hc)
                h_offset = cell_size // 4
                if self.turn == 1:
                    pygame.draw.line(display, Red * 0.6, (h_center[0] - h_offset, h_center[1] - h_offset), (h_center[0] + h_offset, h_center[1] + h_offset), 3)
                    pygame.draw.line(display, Red * 0.6, (h_center[0] - h_offset, h_center[1] + h_offset), (h_center[0] + h_offset, h_center[1] - h_offset), 3)
                else:
                    pygame.draw.circle(display, Blue * 0.6, h_center, h_offset, 3)
                    
            # Draw Xs and Os
            for r in range(10):
                for c in range(10):
                    if self.board[r][c] == 1:
                        center = centerpos(r, c)
                        offset = cell_size // 3
                        pygame.draw.line(display, p1_colour, (center[0] - offset, center[1] - offset), (center[0] + offset, center[1] + offset), 5)
                        pygame.draw.line(display, p1_colour, (center[0] - offset, center[1] + offset), (center[0] + offset, center[1] - offset), 5)
                    elif self.board[r][c] == 2:
                        pygame.draw.circle(display, p2_colour, centerpos(r, c), cell_size // 3, 5)

            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                    pygame.quit()
                    return
                elif self.running and event.type == pygame.MOUSEBUTTONDOWN:
                    mousepos = event.pos
                    
                    # Check if Undo was clicked first
                    if self.undo_rect.collidepoint(mousepos):
                        self.undo()
                    else:
                        clicked_row, clicked_col = get_row_col(mousepos)
                        if clicked_row is not None and clicked_col is not None:
                            self.move(clicked_row, clicked_col, display)
                            self.check_win(display)
            
            pygame.display.update()
