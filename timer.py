# timer.py
import pygame
from config import *

def draw_timers(screen, font, white_time, black_time, turn):
    pygame.draw.rect(screen, (30,30,30), (0, BOARD_HEIGHT, WIDTH, TIMER_HEIGHT))
    wt = max(0, int(white_time))
    bt = max(0, int(black_time))
    white_text = font.render(f"White: {wt//60:02}:{wt%60:02}", True, (255,255,255))
    black_text = font.render(f"Black: {bt//60:02}:{bt%60:02}", True, (255,255,255))
    turn_text = font.render(f"{'White' if turn else 'Black'} to move", True, (200,200,0))
    screen.blit(white_text, (20, BOARD_HEIGHT+20))
    screen.blit(black_text, (WIDTH - black_text.get_width() - 20, BOARD_HEIGHT+20))
    screen.blit(turn_text, ((WIDTH - turn_text.get_width())//2, BOARD_HEIGHT+20))
