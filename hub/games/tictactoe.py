import pygame
import numpy as np
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from game import BoardGame

class TicTacToe(BoardGame):
    def __init__(self, p1, p2):
        super().__init__(p1, p2, 10, 10, "Tic-Tac-Toe")
        self.cell_size = 50

    def check_win(self):
        target = np.full(5, self.turn)
        board = self.board
        
        # Horizontal
        shape_h = (10, 6, 5)
        strides_h = (board.strides[0], board.strides[1], board.strides[1])
        if np.any(np.all(np.lib.stride_tricks.as_strided(board, shape=shape_h, strides=strides_h) == target, axis=2)): return True

        # Vertical
        shape_v = (6, 10, 5)
        strides_v = (board.strides[0], board.strides[1], board.strides[0])
        if np.any(np.all(np.lib.stride_tricks.as_strided(board, shape=shape_v, strides=strides_v) == target, axis=2)): return True

        # Diagonals
        for b in [board, np.fliplr(board)]:
            for offset in range(-5, 6):
                diag = np.diagonal(b, offset=offset)
                if len(diag) >= 5:
                    shape_d = (len(diag) - 4, 5)
                    strides_d = (diag.strides[0], diag.strides[0])
                    if np.any(np.all(np.lib.stride_tricks.as_strided(diag, shape=shape_d, strides=strides_d) == target, axis=1)): return True
        return False

    
