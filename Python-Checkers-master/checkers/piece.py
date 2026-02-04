from .constants import RED, WHITE, SQUARE_SIZE, GREY, CROWN
import pygame

class Piece:
    # Adjust padding for a more balanced look
    PADDING = 18 
    OUTLINE = 3

    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color
        self.king = False
        self.x = 0
        self.y = 0
        self.calc_pos()

    def calc_pos(self):
        # Calculate the center position of the piece
        self.x = SQUARE_SIZE * self.col + SQUARE_SIZE // 2
        self.y = SQUARE_SIZE * self.row + SQUARE_SIZE // 2

    def make_king(self):
        # Set the piece as a king
        self.king = True
    
    def draw(self, win, offset=0):
        radius = SQUARE_SIZE // 2 - self.PADDING
        
        # 1. Draw Shadow (Offset slightly for a 3D effect)
        pygame.draw.circle(win, (20, 20, 20), (self.x + 2, self.y + offset + 4), radius + self.OUTLINE)
        
        # 2. Draw Outer Outline (Border)
        pygame.draw.circle(win, GREY, (self.x, self.y + offset), radius + self.OUTLINE)
        
        # 3. Draw Main Piece Body
        pygame.draw.circle(win, self.color, (self.x, self.y + offset), radius)
        
        # 4. Draw Inner Highlight Ring (Gives it a polished look)
        # We use a slightly lighter/darker color for the ring
        highlight_color = (min(self.color[0] + 30, 255), min(self.color[1] + 30, 255), min(self.color[2] + 30, 255))
        pygame.draw.circle(win, highlight_color, (self.x, self.y + offset), radius - 6, 2)

        # 5. Draw Crown if the piece is a King
        if self.king:
            win.blit(CROWN, (self.x - CROWN.get_width() // 2, self.y + offset - CROWN.get_height() // 2))

    def move(self, row, col):
        # Update logical position and recalculate pixel coordinates
        self.row = row
        self.col = col
        self.calc_pos()

    def __repr__(self):
        return str(self.color)