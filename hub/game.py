import pygame
import numpy as np 
import matplotlib.pyplot as plt 
import sys, os, csv, subprocess
from datetime import datetime
import plot

# Initialize Pygame 
pygame.init()
Width = 800
Height = 600

# COLOURS TODO: MAKE A SEPERATE FILE FOR THIS
White = (255, 255, 255)
Blue = (0, 0, 255)
Yellow = (255, 255, 0)
Red = (255, 0, 0)
Aqua = (0, 255, 255)

p1 = sys.argv[1] 
p2 = sys.argv[2] 

display = pygame.display.set_mode((Width, Height))

# set a caption here:
# TODO:
pygame.display.set_caption(f"Game Arena: {p1} vs {p2}")

# Define some fonts here:
# TODO:
h1 = pygame.font.SysFont('arial', 65, bold=True)  # Main titles
h2 = pygame.font.SysFont('arial', 50, bold=True)  # Subtitles
h3 = pygame.font.SysFont('arial', 35)             # Standard text
h4 = pygame.font.SysFont('arial', 20)             # Small text/UI elements

# TODO: add images for the screen

#initiate the board structure
class BoardGame:
    def __init__(self, p1, p2, rows, cols, name):
        self.p1=p1
        self.p2=p2 
        self.turn = 1 
        self.board = np.zeros((rows, cols), dtype=int) 
        self.game_name = name
        self.winner = None
#if player one then player 2 and vice versa
    def switch_turn(self): 
        self.turn = 3 - self.turn 
#win check (game dependent)
    def check_win(self): 
        raise NotImplementedError("Must use numpy operations")
#GAME MENU      

def main():
#title
    display.fill(Blue)
    title = h1.render("GAME ON",True, Yellow)
    title_rect = title.get_rect(center=(Width//2, Height//4))
    display.blit(title, title_rect)
    #game options
    option1 = h2.render("Tic Tac Toe", True, White)
    option2 = h2.render("Connect Four", True, White)
    option3 = h2.render("Othello", True, White)
    option4 = h2.render("Exit", True, White)
    option1_rect = option1.get_rect(center=(Width//2, Height//2 - 50))
    option2_rect = option2.get_rect(center=(Width//2, Height//2))
    option3_rect = option3.get_rect(center=(Width//2, Height//2 + 50))
    option4_rect = option4.get_rect(center=(Width//2, Height//2 + 100))
    display.blit(option1, option1_rect)
    display.blit(option2, option2_rect)
    display.blit(option3, option3_rect)
    display.blit(option4, option4_rect)
    pygame.display.update()
    running = True
    while running:
    #import the games here 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if option1_rect.collidepoint(mouse_pos):
                    game = TicTacToe(p1, p2)
                    game.gameloop()
                elif option2_rect.collidepoint(mouse_pos):
                    game = Connect4(p1, p2)
                    game.gameloop()
                elif option3_rect.collidepoint(mouse_pos):
                    game = Othello(p1, p2)
                    game.gameloop()
                elif option4_rect.collidepoint(mouse_pos):
                    running = False
                    pygame.quit()
#solves the circular import                     
if __name__ == "__main__":
    from games.connect4 import Connect4
    from games.tictactoe import TicTacToe
    from games.othello import Othello  
    main()
