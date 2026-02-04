import pygame

# --- Display Settings ---
WIDTH, HEIGHT = 880, 880
SCOREBOARD_HEIGHT = 100 # Increased height for a cleaner UI look
TOTAL_HEIGHT = HEIGHT + SCOREBOARD_HEIGHT
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS

# --- Modern Color Palette ---
# Using soft matte tones for a professional appearance
RED = (200, 45, 45)       # Elegant deep red for player pieces
WHITE = (245, 245, 245)   # Clean off-white for opponent pieces
BLUE = (41, 128, 185)     # Calm blue for move highlights
GREY = (50, 50, 50)       # Dark grey for UI borders

# --- Board Colors ---
# Natural forest/cream style for better contrast
LIGHT_SQUARE = (235, 236, 208) # Cream / Bone color
DARK_SQUARE = (119, 149, 86)   # Sage Green color

# --- UI Settings ---
BG_COLOR = (30, 30, 30)   # Dark background for the score panel
TEXT_COLOR = (255, 255, 255) # Pure white for text readability

# --- Assets ---
# Crown icon for King pieces
CROWN = pygame.transform.scale(pygame.image.load('assets/crown.png'), (55, 35))