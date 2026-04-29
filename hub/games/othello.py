# import required modules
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
p2_colour=White
p1_colour=Black
p0_colour=Black
windowsize=(1200,600) 
gamesize=windowsize[0]/3
cell_size=gamesize//8
radius = cell_size//2-5
topleft=(windowsize[0]/4.5,windowsize[1]-25-gamesize) 
boardsize=(gamesize,gamesize)

# get indices from click position
def get_row_col(mousepos):
    x=mousepos[0]
    y=mousepos[1]
    col=(x-topleft[0])//cell_size 
    row=(y-topleft[1])//cell_size
    if col < 0 or col >= 8 or row < 0 or row >= 8: 
        return None, None
    return int(row), int(col)
# findpos of center
def centerpos(row,col): 
    x=topleft[0]+col*cell_size+cell_size//2 
    y=topleft[1]+row*cell_size+cell_size//2
    return (x,y)

class Othello(BoardGame): 
    def __init__(self,p1,p2): 
        # initialise req variables
        super().__init__(p1,p2,8,8,"Othello")
        self.cell_size=cell_size
        self.running=True
        # standard initial setup of 4 circles in center
        self.board[3][3]=2
        self.board[3][4]=1
        self.board[4][3]=1
        self.board[4][4]=2
        self.last_move = None 
        self.undo_rect = pygame.Rect( 80, windowsize[1] - 80, 140, 50)

    # flip the pieces which change colour on some turn
    def get_flips(self, row, col, player):
        if self.board[row][col] != 0:
            return []
        flips = []
        opponent = 3 - player
        directions = [(0,1), (1,0), (0,-1), (-1,0), (1,1), (-1,-1), (1,-1), (-1,1)]
        for dr, dc in directions:
            r, c = row + dr, col + dc
            path = []
            while 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == opponent:
                path.append((r, c))
                r += dr
                c += dc
            if path and 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == player:
                flips.extend(path)
        return flips

    # Determines if the current player has any legal move left
    def has_valid_move(self, player):
        for r in range(8):
            for c in range(8):
                if self.get_flips(r, c, player):
                    return True 
        return False 
    
    def draw_board(self, display):
        # draw board background
        pygame.draw.rect(display, rect, (topleft[0], topleft[1], boardsize[0], boardsize[1]))
        # draw the grid lines
        for i in range(9):
            pygame.draw.line(display, lines, (topleft[0], topleft[1] + i * cell_size), (topleft[0] + boardsize[0], topleft[1] + i * cell_size), 2)
            pygame.draw.line(display, lines, (topleft[0] + i * cell_size, topleft[1]), (topleft[0] + i * cell_size, topleft[1] + boardsize[1]), 2)
        # getting all the possible valid moves    
        valid_moves = []
        for r in range(8):
            for c in range(8):
                if self.get_flips(r, c, self.turn):
                    valid_moves.append((r, c))
        # printing marked hint circles
        for r in range(8):
            for c in range(8):
                center = centerpos(r, c)
                if self.board[r][c] == 1:
                    pygame.draw.circle(display, p1_colour, center, radius)
                elif self.board[r][c] == 2:
                    pygame.draw.circle(display, p2_colour, center, radius)
                elif (r, c) in valid_moves: # drawing that circle, modifying color brightness by multiplying rgb value
                    pygame.draw.circle(display, list(p1_colour*0.8) if self.turn==1 else list(p2_colour*0.8), center, radius // 4)

    # undo a move
    def undo(self):
        if self.last_move:
            row, col, flips, previous_turn = self.last_move
            self.board[row][col] = 0 
            for r, c in flips:
                self.board[r][c] = 3 - previous_turn 
            self.turn = previous_turn 
            self.last_move = None 

    def move(self, row, col, display):
        flips = self.get_flips(row, col, self.turn)
        if not flips:
            return False 
        self.last_move = (row, col, flips, self.turn) # store the move for undo function
        self.board[row][col] = self.turn
        for r, c in flips:
            self.board[r][c] = self.turn
        return True

    # check win condition
    def check_win(self, display):
        self.switch_turn() 
        if not self.has_valid_move(self.turn):
            self.switch_turn() 
            if not self.has_valid_move(self.turn):
                p1_score = np.sum(self.board == 1)
                p2_score = np.sum(self.board == 2)
                self.running = False
                if p1_score > p2_score:
                    self.turn = 1
                elif p2_score > p1_score:
                    self.turn = 2
                super().won(display) 
        return None
        
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        pygame.display.set_caption("Othello")
        if(os.path.exists('hub/background.jpg')):
            bg_img = pygame.image.load('hub/background.jpg')
            bg_img = pygame.transform.scale(bg_img, windowsize)
        else:
            bg_img = None
        # fonts of diff elements
        title_font = pygame.font.SysFont("georgia", 60, bold=True)
        turn_font = pygame.font.SysFont("georgia", 40, italic=True)
        name_font = pygame.font.SysFont("georgia", 45, bold=True)
        score_font = pygame.font.SysFont("georgia", 90, bold=True)
        button_font = pygame.font.SysFont("arial", 25, bold=True)
                
        while(self.running):
            if bg_img:
                #background
                display.blit(bg_img, (0,0))
            else:
                display.fill(fill_colour)
            
            game_title = title_font.render("OTHELLO", True, Yellow)
            display.blit(game_title, (windowsize[0]//2 - game_title.get_width()//2, 30))
            
            current_player = self.p1 if self.turn == 1 else self.p2
            turn_text = turn_font.render(f"Current Turn: {current_player}", True, White)
            display.blit(turn_text, (windowsize[0]//2 - turn_text.get_width()//2, 100))
            
            p1_score = np.sum(self.board == 1)
            p2_score = np.sum(self.board == 2)
            
            p1_box = pygame.Rect(40, 210, 220, 150)
            p2_box = pygame.Rect(windowsize[0] * 0.7 - 165, 210, 230, 150)
            #score boxes

            pygame.draw.rect(display, DarkGray, p1_box)
            pygame.draw.rect(display, DarkGray, p2_box)

            pygame.draw.rect(display, Neon if self.turn == 1 else White, p1_box, 5)
            pygame.draw.rect(display, Neon if self.turn == 2 else White, p2_box, 5)
            
            p1_name_text = name_font.render(self.p1, True, White)
            p1_score_text = score_font.render(str(p1_score), True, Yellow)
            
            p2_name_text = name_font.render(self.p2, True, White)
            p2_score_text = score_font.render(str(p2_score), True, Yellow)
            
            p1_name_rect = p1_name_text.get_rect(center=(150, 250))
            p1_score_rect = p1_score_text.get_rect(center=(150, 310))
            
            # Shifted Player 2 text to center inside the new box
            p2_name_rect = p2_name_text.get_rect(center=(windowsize[0] * 0.7 - 50, 250))
            p2_score_rect = p2_score_text.get_rect(center=(windowsize[0] * 0.7 - 50, 310))
            
            # Setup score display
            display.blit(p1_name_text, p1_name_rect)
            display.blit(p1_score_text, p1_score_rect)
            display.blit(p2_name_text, p2_name_rect)
            display.blit(p2_score_text, p2_score_rect)

            pygame.draw.rect(display, DarkGray, self.undo_rect)
            undo_text = button_font.render("UNDO", True, White) # undo button
            text_rect = undo_text.get_rect(center=self.undo_rect.center)
            display.blit(undo_text, text_rect)

            self.draw_board(display)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                    pygame.quit() 
                    return
                elif self.running and event.type == pygame.MOUSEBUTTONDOWN:
                    mousepos = event.pos
                    if self.undo_rect.collidepoint(mousepos):
                        self.undo()
                    else:
                        clicked_row, clicked_col = get_row_col(mousepos)
                        if clicked_row is not None and clicked_col is not None:
                            if self.move(clicked_row, clicked_col, display):
                                self.draw_board(display)
                                pygame.display.update()
                                self.check_win(display)
