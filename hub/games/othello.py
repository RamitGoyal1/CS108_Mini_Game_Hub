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
    # to be continued
