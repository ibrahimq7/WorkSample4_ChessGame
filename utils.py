# utils.py
import os
import pygame
import chess
from config import BOARD_HEIGHT, SQ_SIZE, PIECE_VALUES

def local_path(filename):
    try:
        base = os.path.dirname(__file__)
    except NameError:
        base = "."
    return os.path.join(base, filename)

def load_sound(filename):
    path = local_path(filename)
    return pygame.mixer.Sound(path) if os.path.exists(path) else None

def get_square_from_mouse(pos):
    x, y = pos
    if y > BOARD_HEIGHT:
        return None
    col = x // SQ_SIZE
    row = y // SQ_SIZE
    return chess.square(col, 7 - row) if 0 <= col < 8 and 0 <= row < 8 else None

def count_material_value(board, color):
    return sum(PIECE_VALUES.get(p.piece_type, 0) for p in board.piece_map().values() if p.color == color)
