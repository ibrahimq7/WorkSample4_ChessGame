# config.py
import chess

WIDTH, HEIGHT = 640, 720
ROWS, COLS = 8, 8
SQ_SIZE = WIDTH // COLS
TIMER_HEIGHT = 80
BOARD_HEIGHT = HEIGHT - TIMER_HEIGHT

LIGHT_COLOR = (240, 217, 181)
DARK_COLOR = (181, 136, 99)
HIGHLIGHT_COLOR = (0, 0, 255, 120)
SELECT_COLOR = (255, 255, 0, 140)
LAST_MOVE_COLOR = (50, 200, 50, 90)
OVERLAY_BG = (0, 0, 0, 180)
RESULT_TEXT_COLOR = (255, 255, 255)

LOW_TIME_BEEP_THRESHOLD = 10.0
BEEP_INTERVAL = 1.0

UNICODE_PIECES = {
    'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
    'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
}

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 1000
}
