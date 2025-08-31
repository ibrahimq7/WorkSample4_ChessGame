# promotion.py
import pygame
import sys
import chess
from config import *

def prompt_promotion(screen, piece_font, color_to_move):
    """
    Blocking overlay to choose a promotion piece.
    Returns chess.QUEEN, rook, bishop or knight.
    """
    choices = [('q', chess.QUEEN), ('r', chess.ROOK), ('b', chess.BISHOP), ('n', chess.KNIGHT)]
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0,0,0,180))
    screen.blit(overlay, (0,0))

    prompt_font = pygame.font.SysFont("Arial", 28)
    title = prompt_font.render("Choose promotion (click or press q/r/b/n)", True, (255,255,255))
    screen.blit(title, ((WIDTH - title.get_width())//2, 120))

    spacing = 110
    start_x = (WIDTH - spacing*len(choices))//2
    y = 240
    rects = []
    for i,(key,pt) in enumerate(choices):
        # choose symbol according to color_to_move
        sym_key = key.upper() if color_to_move==chess.WHITE else key
        sym = UNICODE_PIECES[sym_key]
        txt = piece_font.render(sym, True, (255,255,255))
        r = txt.get_rect(center=(start_x + i*spacing + spacing//2, y))
        screen.blit(txt, r)
        rects.append((r, pt))

    pygame.display.flip()

    # wait for selection
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                mx,my = ev.pos
                for r,pt in rects:
                    if r.collidepoint(mx,my):
                        return pt
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_q: return chess.QUEEN
                if ev.key == pygame.K_r: return chess.ROOK
                if ev.key == pygame.K_b: return chess.BISHOP
                if ev.key == pygame.K_n: return chess.KNIGHT
        pygame.time.wait(10)
