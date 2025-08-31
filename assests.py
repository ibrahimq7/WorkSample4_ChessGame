# assets.py
import pygame
from utils import load_sound
from config import SQ_SIZE

def load_fonts():
    return {
        "piece": pygame.font.SysFont("Segoe UI Symbol", SQ_SIZE - 10),
        "timer": pygame.font.SysFont("Arial", 22),
        "menu": pygame.font.SysFont("Arial", 28),
        "small": pygame.font.SysFont("Arial", 18),
        "big": pygame.font.SysFont("Arial", 72, bold=True),
    }

def load_sounds():
    return {
        "select": load_sound("select.wav"),
        "move": load_sound("move.wav"),
        "capture": load_sound("capture.wav"),
        "beep": load_sound("beep.wav")
    }
