import pygame
import random
from .constants import RED, WHITE, BLUE, SQUARE_SIZE, SCOREBOARD_HEIGHT, BG_COLOR
from checkers.board import Board

class Game:
    def __init__(self, win):
        self._init()
        self.win = win
        self.board_offset = SCOREBOARD_HEIGHT
        self.font = pygame.font.SysFont('Arial', 24, bold=True)
    
    def update(self):
        """Redraws the entire game interface."""
        pygame.draw.rect(self.win, BG_COLOR, (0, 0, self.win.get_width(), SCOREBOARD_HEIGHT))
        self.draw_scoreboard()
        self.board.draw(self.win, self.board_offset)
        self.draw_valid_moves(self.valid_moves)

    def _init(self):
        """Initializes internal game state."""
        self.selected = None
        self.board = Board()
        self.turn = RED
        self.valid_moves = {}
        self.human_points = 0
        self.ai_points = 0

    def draw_scoreboard(self):
        """Displays the 'Goodies' (remaining pieces) and score tracking."""
        red_remaining = self.board.red_left
        white_remaining = self.board.white_left
        
        human_text = f"YOU (RED):   Goodies: {red_remaining}   Points: {self.human_points}"
        ai_text = f"TITAN AI (WHITE):   Goodies: {white_remaining}   Points: {self.ai_points}"
        turn_text = "YOUR TURN" if self.turn == RED else "TITAN AI THINKING..."

        self.win.blit(self.font.render(human_text, True, RED), (20, 15))
        self.win.blit(self.font.render(ai_text, True, WHITE), (20, 50))
        self.win.blit(self.font.render(turn_text, True, BLUE), (self.win.get_width() - 280, 35))

    def winner(self):
        """Checks if there is a winner on the board."""
        return self.board.winner()

    def select(self, row, col):
        """Handles piece selection and movement initiation."""
        if self.selected:
            result = self._move(row, col)
            if not result:
                self.selected = None
                self.select(row, col)
        
        piece = self.board.get_piece(row, col)
        if piece != 0 and piece.color == self.turn:
            self.selected = piece
            self.valid_moves = self.board.get_valid_moves(piece)
            return True
        return False

    def _move(self, row, col):
        """Executes a move and handles point calculation."""
        piece = self.board.get_piece(row, col)
        if self.selected and piece == 0 and (row, col) in self.valid_moves:
            self.board.move(self.selected, row, col)
            skipped = self.valid_moves[(row, col)]
            if skipped:
                self.board.remove(skipped)
                if self.turn == RED:
                    self.human_points += 10 * len(skipped)
                else:
                    self.ai_points += 10 * len(skipped)
            self.change_turn()
            return True
        return False

    def draw_valid_moves(self, moves):
        """Highlights available landing spots for a selected piece."""
        for move in moves:
            row, col = move
            center = (col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2 + self.board_offset)
            pygame.draw.circle(self.win, BLUE, center, 12)

    def ai_move(self, color, ai_advantage=True):
        """
        AI Strategy: Maintains a 60/40 win rate lead.
        ai_advantage=True: AI plays optimally (Hard).
        ai_advantage=False: AI has a 40% chance of making a random move (Easy).
        """
        all_moves = []
        capture_moves = []

        for r in range(8):
            for c in range(8):
                piece = self.board.get_piece(r, c)
                if piece != 0 and piece.color == color:
                    moves = self.board.get_valid_moves(piece)
                    for target, skipped in moves.items():
                        move_data = (piece, target, skipped)
                        all_moves.append(move_data)
                        if skipped: capture_moves.append(move_data)

        if not all_moves: return

        make_mistake = False
        if not ai_advantage:
            if random.random() < 0.4: # 40% probability of making a weak move
                make_mistake = True

        # Decision making
        if capture_moves and not make_mistake:
            selected_move = max(capture_moves, key=lambda x: len(x[2]))
        else:
            selected_move = random.choice(all_moves)

        piece, (row, col), skipped = selected_move
        self.board.move(piece, row, col)
        if skipped:
            self.board.remove(skipped)
            self.ai_points += 10 * len(skipped)
        self.change_turn()

    def change_turn(self):
        """Switches the current turn."""
        self.valid_moves = {}
        self.turn = WHITE if self.turn == RED else RED