import numpy as np

# Basic color definitions for the UI
Neonblue = (57,255,20)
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

import pygame
pygame.init()


h1 = pygame.font.SysFont('trebuchet ms', 75, bold=True)
h2 = pygame.font.SysFont('trebuchet ms', 35, bold=True)
h3 = pygame.font.SysFont('trebuchet ms', 30)
h4 = pygame.font.SysFont('trebuchet ms', 25, bold=True)
