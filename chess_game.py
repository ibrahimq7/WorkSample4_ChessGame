# chess_complete.py
import pygame
import chess
import sys
import time
import random
import os

# --- Settings ---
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

LOW_TIME_BEEP_THRESHOLD = 10.0  # seconds
BEEP_INTERVAL = 1.0  # seconds between beep alerts when low on time

# --- Utilities ---
def local_path(fn):
    try:
        base = os.path.dirname(__file__)
    except NameError:
        base = "."
    return os.path.join(base, fn)

def load_sound(filename):
    path = local_path(filename)
    if os.path.exists(path):
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None
    return None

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

def get_square_from_mouse(pos):
    x, y = pos
    if y > BOARD_HEIGHT:
        return None
    col = x // SQ_SIZE
    row = y // SQ_SIZE
    if 0 <= col < 8 and 0 <= row < 8:
        return chess.square(col, 7 - row)
    return None

def count_material(board, color):
    return sum(1 for sq in chess.SQUARES if board.piece_at(sq) and board.piece_at(sq).color == color)

def overlay_text(screen, text, font):
    overlay = pygame.Surface((WIDTH, BOARD_HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_BG)
    screen.blit(overlay, (0,0))
    txt = font.render(text, True, RESULT_TEXT_COLOR)
    screen.blit(txt, ((WIDTH - txt.get_width())//2, (BOARD_HEIGHT - txt.get_height())//2))

# Smarter-ish bot (capture/check preference + small heuristic)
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
        white_mat = sum((PIECE_VALUES.get(p.piece_type,0) for p in board.piece_map().values() if p.color==chess.WHITE))
        black_mat = sum((PIECE_VALUES.get(p.piece_type,0) for p in board.piece_map().values() if p.color==chess.BLACK))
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

# chess_complete.py
import pygame
import chess
import sys
import time
import random
import os

# --- Settings ---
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

LOW_TIME_BEEP_THRESHOLD = 10.0  # seconds
BEEP_INTERVAL = 1.0  # seconds between beep alerts when low on time

# --- Utilities ---
def local_path(fn):
    try:
        base = os.path.dirname(__file__)
    except NameError:
        base = "."
    return os.path.join(base, fn)

def load_sound(filename):
    path = local_path(filename)
    if os.path.exists(path):
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None
    return None

def draw_board(screen):
    for r in range(ROWS):
        for c in range(COLS):
            color = LIGHT_COLOR if (r + c) % 2 == 0 else DARK_COLOR
            pygame.draw.rect(screen, color, (c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))

def draw_pieces(screen, board, font, dragging_square=None, dragging_pos=None):
    # draw all pieces (skip dragging_square to render it following mouse)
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
    # draw dragging piece on top
    if dragging_square is not None and dragging_pos is not None:
        p = board.piece_at(dragging_square)
        if p:
            symbol = UNICODE_PIECES[p.symbol()]
            text = font.render(symbol, True, (0,0,0))
            rect = text.get_rect(center=dragging_pos)
            screen.blit(text, rect)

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

def get_square_from_mouse(pos):
    x, y = pos
    if y > BOARD_HEIGHT:
        return None
    col = x // SQ_SIZE
    row = y // SQ_SIZE
    if 0 <= col < 8 and 0 <= row < 8:
        return chess.square(col, 7 - row)
    return None

def count_material_value(board, color):
    # returns material sum (weighted by PIECE_VALUES) for a color
    total = 0
    for sq, p in board.piece_map().items():
        if p.color == color:
            total += PIECE_VALUES.get(p.piece_type, 0)
    return total

def overlay_text(screen, text, font):
    overlay = pygame.Surface((WIDTH, BOARD_HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_BG)
    screen.blit(overlay, (0,0))
    txt = font.render(text, True, RESULT_TEXT_COLOR)
    screen.blit(txt, ((WIDTH - txt.get_width())//2, (BOARD_HEIGHT - txt.get_height())//2))

# Smarter-ish bot (capture/check preference + small heuristic)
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
        # material after move
        white_mat = sum((PIECE_VALUES.get(p.piece_type,0) for p in board.piece_map().values() if p.color==chess.WHITE))
        black_mat = sum((PIECE_VALUES.get(p.piece_type,0) for p in board.piece_map().values() if p.color==chess.BLACK))
        # prefer moves that improve side to move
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

# Promotion overlay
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

# --- Main program ---
def main():
    pygame.init()
    try:
        pygame.mixer.init()
    except Exception:
        pass

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Complete Chess")
    clock = pygame.time.Clock()

    piece_font = pygame.font.SysFont("Segoe UI Symbol", SQ_SIZE - 10)
    timer_font = pygame.font.SysFont("Arial", 22)
    menu_font = pygame.font.SysFont("Arial", 28)
    small_font = pygame.font.SysFont("Arial", 18)
    big_font = pygame.font.SysFont("Arial", 72, bold=True)

    # sounds (optional)
    select_snd = load_sound("select.wav")
    move_snd = load_sound("move.wav")
    capture_snd = load_sound("capture.wav")
    beep_snd = load_sound("beep.wav")

    # start menu
    def start_menu():
        while True:
            screen.fill((40,40,40))
            title = menu_font.render("Choose Mode", True, (255,255,255))
            pvp = menu_font.render("1) Player vs Player", True, (220,220,220))
            pvb = menu_font.render("2) Player vs Bot", True, (220,220,220))
            instr = small_font.render("Click option or press 1 / 2. Esc to quit.", True, (200,200,200))
            screen.blit(title, ((WIDTH-title.get_width())//2, 120))
            screen.blit(pvp, ((WIDTH-pvp.get_width())//2, 220))
            screen.blit(pvb, ((WIDTH-pvb.get_width())//2, 270))
            screen.blit(instr, ((WIDTH-instr.get_width())//2, 340))
            pygame.display.flip()
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_1:
                        return False
                    elif ev.key == pygame.K_2:
                        return True
                    elif ev.key == pygame.K_ESCAPE:
                        pygame.quit(); sys.exit()
                elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                    mx,my = pygame.mouse.get_pos()
                    if 220 < my < 250:
                        return False
                    if 270 < my < 300:
                        return True
            clock.tick(30)

    play_vs_bot = start_menu()

    board = chess.Board()
    white_time = black_time = 600.0  # 10 minutes
    last_tick = time.time()

    hover_square = None
    selected_square = None
    legal_moves = []
    dragging = False
    dragging_square = None
    dragging_pos = None
    last_move = None
    game_over = False
    game_result_text = None

    # double click tracking
    last_click_time = 0
    last_click_sq = None
    double_click_thresh = 400  # ms

    # beep timers
    last_beep_time_white = 0
    last_beep_time_black = 0

    while True:
        now = time.time()
        dt = now - last_tick
        last_tick = now

        if not game_over:
            if board.turn == chess.WHITE:
                white_time -= dt
            else:
                black_time -= dt

            # check timeouts
            if white_time <= 0 or black_time <= 0:
                wmat = count_material_value(board, chess.WHITE)
                bmat = count_material_value(board, chess.BLACK)
                # both timed out
                if white_time <= 0 and black_time <= 0:
                    if wmat < bmat:
                        game_result_text = "Black WINS"
                    elif bmat < wmat:
                        game_result_text = "White WINS"
                    else:
                        game_result_text = "DRAW"
                elif white_time <= 0:
                    # white timed out -> black wins except when white has strictly more material?
                    # common rule: if player flags but opponent has insufficient material, draw; else opponent wins.
                    if wmat < bmat:
                        game_result_text = "Black WINS"
                    elif bmat < wmat:
                        game_result_text = "White WINS"
                    else:
                        game_result_text = "Black WINS"
                else:
                    if bmat < wmat:
                        game_result_text = "White WINS"
                    elif wmat < bmat:
                        game_result_text = "Black WINS"
                    else:
                        game_result_text = "White WINS"
                print(game_result_text)
                game_over = True

        # beep on low time
        if not game_over:
            cur_t = pygame.time.get_ticks() / 1000.0
            if board.turn == chess.WHITE and white_time <= LOW_TIME_BEEP_THRESHOLD and white_time>0:
                if cur_t - last_beep_time_white >= BEEP_INTERVAL:
                    last_beep_time_white = cur_t
                    if beep_snd:
                        beep_snd.play()
            if board.turn == chess.BLACK and black_time <= LOW_TIME_BEEP_THRESHOLD and black_time>0:
                if cur_t - last_beep_time_black >= BEEP_INTERVAL:
                    last_beep_time_black = cur_t
                    if beep_snd:
                        beep_snd.play()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if game_over:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    board = chess.Board()
                    white_time = black_time = 600.0
                    selected_square = None
                    legal_moves = []
                    last_move = None
                    game_over = False
                    game_result_text = None
                continue

            # mouse motion: hover -> show legal moves for piece under cursor (if friendly)
            if event.type == pygame.MOUSEMOTION:
                dragging_pos = event.pos
                sq = get_square_from_mouse(event.pos)
                hover_square = sq
                if not dragging:
                    if sq is not None:
                        p = board.piece_at(sq)
                        if p and p.color == board.turn:
                            legal_moves = [m for m in board.legal_moves if m.from_square == sq]
                        else:
                            if selected_square is None:
                                legal_moves = []
                    else:
                        if selected_square is None:
                            legal_moves = []
                else:
                    # keep hand cursor while dragging
                    try:
                        pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_HAND)
                    except Exception:
                        pass

            # mouse down: detect double click or single click selection / click-to-move
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                sq = get_square_from_mouse(event.pos)
                click_time = pygame.time.get_ticks()
                double_click = False
                if sq is not None and sq == last_click_sq and (click_time - last_click_time) <= double_click_thresh:
                    double_click = True
                # update last click trackers
                last_click_time = click_time
                last_click_sq = sq

                piece = board.piece_at(sq) if sq is not None else None

                if double_click and piece and piece.color == board.turn:
                    # Start drag mode immediately on second click
                    dragging = True
                    dragging_square = sq
                    dragging_pos = event.pos
                    legal_moves = [m for m in board.legal_moves if m.from_square == sq]
                    if select_snd:
                        select_snd.play()
                    try:
                        pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_HAND)
                    except Exception:
                        pass
                    selected_square = sq
                    continue

                # single click
                if sq is not None:
                    if piece and piece.color == board.turn:
                        # select that piece
                        selected_square = sq
                        legal_moves = [m for m in board.legal_moves if m.from_square == sq]
                        if select_snd:
                            select_snd.play()
                    elif selected_square is not None:
                        # click-to-move attempt
                        mv = chess.Move(selected_square, sq)
                        # handle promotion if necessary
                        if board.piece_at(selected_square) and board.piece_at(selected_square).piece_type == chess.PAWN:
                            tr = chess.square_rank(sq)
                            if (board.turn == chess.WHITE and tr == 7) or (board.turn == chess.BLACK and tr == 0):
                                if play_vs_bot:
                                    mv = chess.Move(selected_square, sq, promotion=chess.QUEEN)
                                else:
                                    prom = prompt_promotion(screen, piece_font, board.turn)
                                    mv = chess.Move(selected_square, sq, promotion=prom)
                        if mv in board.legal_moves:
                            captured = board.piece_at(sq) is not None
                            board.push(mv)
                            last_move = mv
                            if captured and capture_snd:
                                capture_snd.play()
                            elif move_snd:
                                move_snd.play()
                            selected_square = None
                            legal_moves = []
                            # bot reply if enabled and game not over
                            if play_vs_bot and not board.is_game_over() and board.turn == chess.BLACK:
                                pygame.time.wait(200)
                                bot_mv = choose_bot_move(board)
                                if bot_mv:
                                    # ensure bot promotions become a queen by default
                                    if bot_mv.promotion is None and board.piece_at(bot_mv.from_square).piece_type == chess.PAWN:
                                        trb = chess.square_rank(bot_mv.to_square)
                                        if (board.turn == chess.WHITE and trb == 7) or (board.turn == chess.BLACK and trb == 0):
                                            bot_mv = chess.Move(bot_mv.from_square, bot_mv.to_square, promotion=chess.QUEEN)
                                    captured_b = board.piece_at(bot_mv.to_square) is not None
                                    board.push(bot_mv)
                                    last_move = bot_mv
                                    if captured_b and capture_snd:
                                        capture_snd.play()
                                    elif move_snd:
                                        move_snd.play()
                        else:
                            selected_square = None
                            legal_moves = []
                    else:
                        # clicked empty with no selection: nothing
                        selected_square = None
                        legal_moves = []

            # right-click cancels selection
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                selected_square = None
                legal_moves = []

            # mouse up: handle dropping when dragging
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and dragging:
                to_sq = get_square_from_mouse(event.pos)
                mv = None
                if to_sq is not None:
                    mv = chess.Move(dragging_square, to_sq)
                # handle promotion while dragging
                if mv and board.piece_at(dragging_square) and board.piece_at(dragging_square).piece_type == chess.PAWN:
                    tr = chess.square_rank(to_sq)
                    if (board.turn == chess.WHITE and tr == 7) or (board.turn == chess.BLACK and tr == 0):
                        if play_vs_bot:
                            mv = chess.Move(dragging_square, to_sq, promotion=chess.QUEEN)
                        else:
                            prom = prompt_promotion(screen, piece_font, board.turn)
                            mv = chess.Move(dragging_square, to_sq, promotion=prom)
                if mv and mv in [m for m in board.legal_moves if m.from_square == dragging_square]:
                    captured = board.piece_at(to_sq) is not None
                    board.push(mv)
                    last_move = mv
                    if captured and capture_snd:
                        capture_snd.play()
                    elif move_snd:
                        move_snd.play()
                    if play_vs_bot and not board.is_game_over() and board.turn == chess.BLACK:
                        pygame.time.wait(200)
                        bot_mv = choose_bot_move(board)
                        if bot_mv:
                            if bot_mv.promotion is None and board.piece_at(bot_mv.from_square).piece_type == chess.PAWN:
                                trb = chess.square_rank(bot_mv.to_square)
                                if (board.turn == chess.WHITE and trb == 7) or (board.turn == chess.BLACK and trb == 0):
                                    bot_mv = chess.Move(bot_mv.from_square, bot_mv.to_square, promotion=chess.QUEEN)
                            captured_b = board.piece_at(bot_mv.to_square) is not None
                            board.push(bot_mv)
                            last_move = bot_mv
                            if captured_b and capture_snd:
                                capture_snd.play()
                            elif move_snd:
                                move_snd.play()
                # cleanup
                dragging = False
                dragging_square = None
                dragging_pos = None
                legal_moves = []
                selected_square = None
                try:
                    pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_ARROW)
                except Exception:
                    pass

            # keyboard events: Undo (U), Restart (R)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_u:
                    # Undo last one or two moves depending on mode
                    if len(board.move_stack) >= 1:
                        board.pop()
                        # if vs bot and stack still non-empty and last move was bot's, pop one more to undo player+bot
                        if play_vs_bot and len(board.move_stack) >= 1:
                            board.pop()
                        selected_square = None
                        legal_moves = []
                        last_move = None
                if event.key == pygame.K_r:
                    board = chess.Board()
                    white_time = black_time = 600.0
                    selected_square = None
                    legal_moves = []
                    last_move = None
                    game_over = False
                    game_result_text = None

        # Check game end conditions
        if not game_over:
            if board.is_checkmate():
                winner = "Black" if board.turn == chess.WHITE else "White"
                game_result_text = f"{winner} WINS"
                print("Checkmate:", game_result_text)
                game_over = True
            elif board.is_stalemate() or board.is_insufficient_material():
                game_result_text = "DRAW"
                print("Game Drawn:", game_result_text)
                game_over = True

        # Drawing
        screen.fill((0,0,0))
        draw_board(screen)

        # last move highlight
        if last_move:
            hl = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
            hl.fill(LAST_MOVE_COLOR)
            for sq in (last_move.from_square, last_move.to_square):
                c = chess.square_file(sq)
                r = 7 - chess.square_rank(sq)
                screen.blit(hl, (c*SQ_SIZE, r*SQ_SIZE))

        # draw legal moves only when hovering a piece, selected, or dragging
        if legal_moves:
            hl = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
            hl.fill(HIGHLIGHT_COLOR)
            for m in legal_moves:
                to = m.to_square
                c = chess.square_file(to)
                r = 7 - chess.square_rank(to)
                screen.blit(hl, (c*SQ_SIZE, r*SQ_SIZE))

        # selected square highlight
        if selected_square is not None:
            ss = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
            ss.fill(SELECT_COLOR)
            c = chess.square_file(selected_square)
            r = 7 - chess.square_rank(selected_square)
            screen.blit(ss, (c*SQ_SIZE, r*SQ_SIZE))

        draw_pieces(screen, board, piece_font, dragging_square, dragging_pos)
        draw_timers(screen, timer_font, white_time, black_time, board.turn)

        status = "Playing vs Bot" if play_vs_bot else "Player vs Player"
        stat_txt = small_font.render(status + "  -  U:Undo  R:Restart", True, (200,200,200))
        screen.blit(stat_txt, (10, BOARD_HEIGHT - 24))

        if game_over and game_result_text:
            overlay_text(screen, game_result_text, big_font)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
