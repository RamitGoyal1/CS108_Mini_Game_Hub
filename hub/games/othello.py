# import the required modules
import datetime
from game import BoardGame
import numpy as np
import pygame
import time
from pygame.locals import *
import os

# colors for make game look nice
Black = (0, 0, 0)
White = (255, 255, 255)
Green = (34, 139, 34)  # green like grass outside
Red = (255, 0, 0)

# put color in variable
bg_colour = Green
line_colour = Black
p1_colour = Black # player one is dark circle
p2_colour = White # player two is light circle
cell_size = 80
windowsize = (640, 640)
boardsize = (640, 640)
topleft = (0, 0)
radius = 35

# function find what box mouse touch
def get_row_col(mousepos):
    x = mousepos[0]
    y = mousepos[1]
    col = (x - topleft[0]) // cell_size
    row = (y - topleft[1]) // cell_size
    if col < 0 or col >= 8 or row < 0 or row >= 8:
        return None, None # mouse go outside, of no use here
    return int(row), int(col)

# find middle of box to put circle perfect
def centerpos(row, col): 
    x = topleft[0] + col * cell_size + cell_size // 2
    y = topleft[1] + row * cell_size + cell_size // 2
    return (x, y)

class Othello(BoardGame): # baby class from big BoardGame
    def __init__(self, p1, p2): 
        # game have 8x8 squares
        super().__init__(p1, p2, 8, 8, "Othello")
        self.cell_size = cell_size
        self.running = True
        
        # start game put 4 circles in middle
        # 1 is black guy, 2 is white guy
        self.board[3][3] = 2
        self.board[3][4] = 1
        self.board[4][3] = 1
        self.board[4][4] = 2

# look for enemy to flip over
    def get_flips(self, row, col, player):
        # if box not empty, no put piece here!
        if self.board[row][col] != 0:
            return []
        
        flips = []
        opponent = 3 - player
        # look all 8 ways like spider
        directions = [(0,1), (1,0), (0,-1), (-1,0), (1,1), (-1,-1), (1,-1), (-1,1)]
        
        for dr, dc in directions:
            r, c = row + dr, col + dc
            path = []
            # walk until no more enemy
            while 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == opponent:
                path.append((r, c))
                r += dr
                c += dc
            # if find own piece after enemy, we trap them!
            if path and 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == player:
                flips.extend(path)
                
        return flips

# ask if player can do any move
    def has_valid_move(self, player):
        # TA say we can loop here, so we loop!
        for r in range(8):
            for c in range(8):
                if self.get_flips(r, c, player):
                    return True # yes, player can play
        return False # oh no, player stuck

# make the picture on screen
    def draw_board(self, display):
        display.fill(bg_colour) # paint whole thing green
        
        # draw lines so looks like grid
        for i in range(1, 8):
            pygame.draw.line(display, line_colour, (0, i * cell_size), (windowsize[0], i * cell_size), 2)
            pygame.draw.line(display, line_colour, (i * cell_size, 0), (i * cell_size, windowsize[1]), 2)
            
        # put circles on board
        for r in range(8):
            for c in range(8):
                if self.board[r][c] == 1:
                    pygame.draw.circle(display, p1_colour, centerpos(r, c), radius)
                elif self.board[r][c] == 2:
                    pygame.draw.circle(display, p2_colour, centerpos(r, c), radius)
        
        valid_moves = []
        for r in range(8):
            for c in range(8):
                if self.get_flips(r, c, self.turn):
                    valid_moves.append((r, c))

        for r in range(8):
            for c in range(8):
                center = centerpos(r, c)
                if self.board[r][c] == 1:
                    pygame.draw.circle(display, p1_colour, center, radius)
                elif self.board[r][c] == 2:
                    pygame.draw.circle(display, p2_colour, center, radius)
                # NEW: Draw a small hint for valid moves
                elif (r, c) in valid_moves:
                    pygame.draw.circle(display, (0, 100, 0), center, radius // 4) 
        pygame.display.update() # show to human eyes

# do the move when click
    def move(self, row, col, display):
        flips = self.get_flips(row, col, self.turn)
        if not flips:
            return False # bad click, no enemy trapped

        # good click! put piece and flip enemies
        self.board[row][col] = self.turn
        for r, c in flips:
            self.board[r][c] = self.turn
            
        return True

# someone finish game
    def won(self, display, p1_score, p2_score):
        # who have more pieces?
        if p1_score > p2_score:
            winner_name = self.p1
            loser_name = self.p2
        elif p2_score > p1_score:
            winner_name = self.p2
            loser_name = self.p1
        else:
            winner_name = "Draw"
            loser_name = "Draw" # both same!

        self.winner = winner_name
        self.running = False # stop the game loop
        
        font = pygame.font.SysFont(None, 70)
        if winner_name == "Draw":
            text = font.render("It's a Tie!", True, Red, White)
        else:
            text = font.render(f"{winner_name} wins!", True, Red, White) # make big text
            
        text_rect = text.get_rect(center=(windowsize[0]//2, windowsize[1]//2))
        display.blit(text, text_rect)
        pygame.display.update()

        # write in file for memory
        with open('history.csv', 'a') as f:
            f.write(f"{winner_name},{loser_name},{self.game_name},{datetime.date.today()}\n")
        time.sleep(3) # wait little bit
        os.system('bash hub/leaderboard.sh Othello') # shout to bash script 

        # we need to tell python to look one folder up for plot.py
        import sys
        sys.path.append("..") # this says "look in the parent folder too"
        
        try:
            import plot
            plot.show_stats()
        except:
            print("could not find or run plot.py")
        return winner_name

# look if game over
    def check_win(self, display):
        self.switch_turn() # give turn to other guy
        self.draw_board(display)

        
        # if other guy cannot move, we skip him!
        if not self.has_valid_move(self.turn):
            self.switch_turn() # skip! back to first guy
            
            # if first guy also cannot move, game die
            if not self.has_valid_move(self.turn):
                # numpy magic do counting, no loops!
                p1_score = np.sum(self.board == 1)
                p2_score = np.sum(self.board == 2)
                return self.won(display, p1_score, p2_score)
        
        return None
        
# big circle loop of game
    def gameloop(self):
        display = pygame.display.set_mode(windowsize)
        self.draw_board(display)
                
        while self.running: # keep going until stop
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                    pygame.quit() # bye bye window
                    return
                elif self.running and event.type == pygame.MOUSEBUTTONDOWN:
                    mousepos = event.pos
                    clicked_row, clicked_col = get_row_col(mousepos)
                    if clicked_row is not None and clicked_col is not None:
                        # if click is good move, check if game over
                        if self.move(clicked_row, clicked_col, display):
                            self.check_win(display)
