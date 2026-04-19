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
