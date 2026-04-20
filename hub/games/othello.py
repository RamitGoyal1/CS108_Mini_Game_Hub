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
