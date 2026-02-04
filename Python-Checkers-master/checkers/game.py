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
        # Draw the scoreboard background
        pygame.draw.rect(self.win, BG_COLOR, (0, 0, self.win.get_width(), SCOREBOARD_HEIGHT))
        self.draw_scoreboard()
        # Draw board and pieces
        self.board.draw(self.win, self.board_offset)
        self.draw_valid_moves(self.valid_moves)

    def _init(self):
        self.selected = None
        self.board = Board()
        self.turn = RED
        self.valid_moves = {}
        self.human_points = 0
        self.ai_points = 0

    def draw_scoreboard(self):
        # Goodies tracking: starts at 12 and counts down
        red_remaining = self.board.red_left
        white_remaining = self.board.white_left

        human_text = f"YOU (RED):   Goodies: {red_remaining}   Points: {self.human_points}"
        ai_text = f"AI (WHITE):   Goodies: {white_remaining}   Points: {self.ai_points}"
        turn_text = "YOUR TURN" if self.turn == RED else "AI THINKING..."

        self.win.blit(self.font.render(human_text, True, RED), (20, 15))
        self.win.blit(self.font.render(ai_text, True, WHITE), (20, 50))
        
        # Turn indicator on the right side
        indicator_surf = self.font.render(turn_text, True, BLUE)
        self.win.blit(indicator_surf, (self.win.get_width() - 220, 35))

    def winner(self):
        return self.board.winner()

    def select(self, row, col):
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
        for move in moves:
            row, col = move
            center = (col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2 + self.board_offset)
            pygame.draw.circle(self.win, BLUE, center, 12)

    def ai_move(self, color, smart_mode=True):
        """Adaptive AI logic to maintain 50/50 win rate"""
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

        if smart_mode:
            # High Difficulty: Always take the biggest capture
            selected_move = max(capture_moves, key=lambda x: len(x[2])) if capture_moves else random.choice(all_moves)
        else:
            # Low Difficulty: Intentionally avoid captures to let player win
            non_captures = [m for m in all_moves if not m[2]]
            selected_move = random.choice(non_captures) if non_captures else random.choice(all_moves)

        piece, (row, col), skipped = selected_move
        self.board.move(piece, row, col)
        if skipped:
            self.board.remove(skipped)
            self.ai_points += 10 * len(skipped)
        self.change_turn()

    def change_turn(self):
        self.valid_moves = {}
        self.turn = WHITE if self.turn == RED else RED