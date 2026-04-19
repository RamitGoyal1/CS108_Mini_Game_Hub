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
