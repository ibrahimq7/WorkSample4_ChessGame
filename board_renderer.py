# board_renderer.py
import pygame
import chess
from config import *


def draw_board(screen):
    for r in range(ROWS):
        for c in range(COLS):
            color = LIGHT_COLOR if (r + c) % 2 == 0 else DARK_COLOR
            pygame.draw.rect(screen, color, (c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))

def draw_pieces(screen, board, font, dragging_square=None, dragging_pos=None):
    for sq in chess.SQUARES:
        if sq == dragging_square:
            continue
        piece = board.piece_at(sq)
        if piece:
            col = chess.square_file(sq)
            row = 7 - chess.square_rank(sq)
            symbol = UNICODE_PIECES[piece.symbol()]
            text = font.render(symbol, True, (0,0,0))
            rect = text.get_rect(center=(col*SQ_SIZE + SQ_SIZE//2, row*SQ_SIZE + SQ_SIZE//2))
            screen.blit(text, rect)
    if dragging_square is not None and dragging_pos is not None:
        p = board.piece_at(dragging_square)
        if p:
            symbol = UNICODE_PIECES[p.symbol()]
            text = font.render(symbol, True, (0,0,0))
            rect = text.get_rect(center=dragging_pos)
            screen.blit(text, rect)

def overlay_text(screen, text, font):
    overlay = pygame.Surface((WIDTH, BOARD_HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_BG)
    screen.blit(overlay, (0, 0))
    txt = font.render(text, True, RESULT_TEXT_COLOR)
    screen.blit(txt, ((WIDTH - txt.get_width()) // 2, (BOARD_HEIGHT - txt.get_height()) // 2))
