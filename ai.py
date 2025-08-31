# ai.py
import random
import chess
from config import PIECE_VALUES

def choose_bot_move(board):
    moves = list(board.legal_moves)
    if not moves:
        return None
    best, best_score = [], -1e9
    for mv in moves:
        score = 0
        captured = board.piece_at(mv.to_square)
        if captured:
            score += PIECE_VALUES.get(captured.piece_type, 1)*100
        board.push(mv)
        if board.is_check():
            score += 30
        white_mat = sum(PIECE_VALUES.get(p.piece_type, 0) for p in board.piece_map().values() if p.color == chess.WHITE)
        black_mat = sum(PIECE_VALUES.get(p.piece_type, 0) for p in board.piece_map().values() if p.color == chess.BLACK)
        mat_diff = (black_mat - white_mat) if board.turn == chess.WHITE else (white_mat - black_mat)
        score += mat_diff * 2
        board.pop()
        score += random.random()*0.1
        if score > best_score:
            best_score = score
            best = [mv]
        elif abs(score - best_score) < 1e-6:
            best.append(mv)
    return random.choice(best)
