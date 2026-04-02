import pygame
import numpy as np 
import matplotlib.pyplot as plt 
import sys, os, csv, subprocess
from datetime import datetime
#import from other file
from games.tictactoe import TicTacToe
from games.connect4 import ConnectFour

# Base Class [cite: 35, 36]
#initiate the board structure
class BoardGame:
    def _init_(self, p1, p2, rows, cols, name):
        self.players = [p1, p2] 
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
