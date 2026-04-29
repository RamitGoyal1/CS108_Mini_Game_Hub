# import the modules
import datetime
from game import BoardGame
import numpy as np
import pygame
import time
from pygame.locals import *
import os

# define design attributes
Black = (0, 0, 0)
White = (255, 255, 255)
Red = (255, 0, 0)
Blue = (0, 0, 255)

# assign design attributes
bg_colour = White
line_colour = Black
p1_colour = Red # X
p2_colour = Blue # O
cell_size = 60
windowsize = (600, 600)
boardsize = (600, 600)
topleft = (0, 0)

# finding the row and col for a mouse click
def get_row_col(mousepos):
    x = mousepos[0]
    y = mousepos[1]
    col = (x - topleft[0]) // cell_size
    row = (y - topleft[1]) // cell_size
    if col < 0 or col >= 10 or row < 0 or row >= 10:
        return None, None
    return int(row), int(col)

# function for center position 
def centerpos(row, col): # will use this for centering X and O
    x = topleft[0] + col * cell_size + cell_size // 2
    y = topleft[1] + row * cell_size + cell_size // 2
    return (x, y)

class TicTacToe(BoardGame): # children class
    # functions inside class TicTacToe

    # __init__
    def __init__(self, p1, p2): 
        # Played on a 10x10 board 
        super().__init__(p1, p2, 10, 10, "TicTacToe")
        self.cell_size = cell_size
        self.running = True

    # game move
    def move(self, row, col, display): # gets triggered if player clicks on the board
        if row is None or col is None: # illegal click
            return 
        
        if self.board[row][col] != 0: # check if cell is empty
            return 
            
        self.board[row][col] = self.turn # fill the board with the player's move
        
        # Draw X or O
        center = centerpos(row, col)
        offset = cell_size // 3
        if self.turn == 1: # logic for drawing the cross
            pygame.draw.line(display, p1_colour, (center[0] - offset, center[1] - offset), (center[0] + offset, center[1] + offset), 5)
            pygame.draw.line(display, p1_colour, (center[0] - offset, center[1] + offset), (center[0] + offset, center[1] - offset), 5)
        else: # logic for drawing the circle
            pygame.draw.circle(display, p2_colour, center, offset, 5)
            
        pygame.display.update()

    # function for post win functionality
    def won(self, display, r1, c1, r2, c2): # this function is called when someone wins
        start_pos = centerpos(r1, c1) 
        end_pos = centerpos(r2, c2) 
        pygame.draw.line(display, Black, start_pos, end_pos, 10) 
        
        winner_name = self.p1 if self.turn == 1 else self.p2 
        loser_name = self.p2 if self.turn == 1 else self.p1
        self.winner = self.turn
        self.running = False
        
        font = pygame.font.SysFont(None, 70)
        text = font.render(f"{winner_name} wins!", True, Black, White)
        text_rect = text.get_rect(center=(windowsize[0]//2, windowsize[1]//2))
        display.blit(text, text_rect)
        pygame.display.update()
        
        # update history.csv file 
        with open('history.csv', 'a') as f:
            f.write(f"{winner_name},{loser_name},{self.game_name},{datetime.date.today()}\n")
        time.sleep(0.5)
        os.system('bash hub/leaderboard.sh TicTacToe') # call the leaderboard script 

        # we need to tell python to look one folder up for plot.py
        import sys
        sys.path.append("..") # this says "look in the parent folder too"
        
        try:
            import plot
            plot.show_stats()
        except:
            print("could not find or run plot.py")
            
        return winner_name

    # win condition
    def check_win(self, display):
        # Players need 5 marks in a row to win 
        # Checked using array operations instead of manual loops
        b = np.array(self.board) == self.turn  
        
        # Horizontal win check
        winmatrix = b[:, 0:6] & b[:, 1:7] & b[:, 2:8] & b[:, 3:9] & b[:, 4:10]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0], c[0]+4)
            
        # Vertical win check
        winmatrix = b[0:6, :] & b[1:7, :] & b[2:8, :] & b[3:9, :] & b[4:10, :]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+4, c[0])
            
        # Main diagonal win check 
        winmatrix = b[0:6, 0:6] & b[1:7, 1:7] & b[2:8, 2:8] & b[3:9, 3:9] & b[4:10, 4:10]
        if winmatrix.any():
            r, c = np.where(winmatrix)
            return self.won(display, r[0], c[0], r[0]+4, c[0]+4)
            
        # Anti-diagonal win check 
        winmatrix = b[4:10, 0:6] & b[3:9, 1:7] & b[2:8, 2:8] & b[1:7, 3:9] & b[0:6, 4:10]
        if winmatrix.any(): 
            r, c = np.where(winmatrix)
            return self.won(display, r[0]+4, c[0], r[0], c[0]+4)
            
        self.switch_turn()  
        return None
        
    # game loop
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        display.fill(bg_colour)
        
        # Draw the 10x10 grid
        for i in range(1, 10):
            # Horizontal lines
            pygame.draw.line(display, line_colour, (0, i * cell_size), (windowsize[0], i * cell_size), 2)
            # Vertical lines
            pygame.draw.line(display, line_colour, (i * cell_size, 0), (i * cell_size, windowsize[1]), 2)
            
        pygame.display.update()

        while self.running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                    pygame.quit()
                    return
                elif self.running and event.type == pygame.MOUSEBUTTONDOWN:
                    mousepos = event.pos
                    clicked_row, clicked_col = get_row_col(mousepos)
                    if clicked_row is not None and clicked_col is not None:
                        self.move(clicked_row, clicked_col, display)
                        self.check_win(display)
