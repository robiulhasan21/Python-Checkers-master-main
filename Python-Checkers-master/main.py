import pygame
import random
import sys
from checkers.constants import WIDTH, HEIGHT, TOTAL_HEIGHT, SCOREBOARD_HEIGHT, SQUARE_SIZE, RED, WHITE, BLUE
from checkers.game import Game

# Pygame Setup
pygame.init()
FPS = 60
WIN = pygame.display.set_mode((WIDTH, TOTAL_HEIGHT))
pygame.display.set_caption('Titan AI Checkers')

# Global Session Statistics
TOTAL_GAMES = 0
WINS = {'human': 0, 'ai': 0}
particles = []

class Particle:
    """Visual fireworks/celebration particle effect."""
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.vx, self.vy = random.uniform(-6, 6), random.uniform(-6, 6)
        self.color = color
        self.life = 80

    def update(self):
        self.x += self.vx; self.y += self.vy; self.vy += 0.1; self.life -= 1

    def draw(self, win):
        if self.life > 0:
            size = max(1, int(6 * (self.life / 80)))
            pygame.draw.circle(win, self.color, (int(self.x), int(self.y)), size)

def draw_victory_screen(win, winner_color, winner_name):
    """Draws the final victory celebration overlay."""
    overlay = pygame.Surface((WIDTH, TOTAL_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180)); win.blit(overlay, (0, 0))
    
    # Spawn fireworks occasionally
    if random.random() < 0.15:
        sx, sy = random.randint(100, WIDTH-100), random.randint(100, HEIGHT)
        for _ in range(25): particles.append(Particle(sx, sy, winner_color))

    for p in particles: p.update(); p.draw(win)

    # Animated Title Text
    bounce = int(pygame.time.get_ticks() / 250) % 15
    title_font = pygame.font.SysFont('Verdana', 75, bold=True)
    display_name = "TITAN AI" if winner_name == "AI" else "YOU"
    txt_surf = title_font.render(f"{display_name} WINS!", True, winner_color)
    win.blit(txt_surf, (WIDTH//2 - txt_surf.get_width()//2, TOTAL_HEIGHT//2 - 100 + bounce))

    # Control Information UI Card
    card_rect = pygame.Rect(WIDTH//2 - 180, TOTAL_HEIGHT//2 + 20, 360, 140)
    pygame.draw.rect(win, (45, 45, 45), card_rect, border_radius=15)
    pygame.draw.rect(win, winner_color, card_rect, 2, border_radius=15)
    
    font_sub = pygame.font.SysFont('Arial', 22, bold=True)
    score_txt = font_sub.render(f"WINS - YOU: {WINS['human']} | TITAN AI: {WINS['ai']}", True, (255, 255, 255))
    rematch_txt = font_sub.render("Press [ SPACE ] to Rematch", True, (0, 255, 0))
    quit_txt = font_sub.render("Press [ Q ] to Quit Game", True, (255, 50, 50))
    
    win.blit(score_txt, (card_rect.centerx - score_txt.get_width()//2, card_rect.y + 20))
    win.blit(rematch_txt, (card_rect.centerx - rematch_txt.get_width()//2, card_rect.y + 60))
    win.blit(quit_txt, (card_rect.centerx - quit_txt.get_width()//2, card_rect.y + 95))

def main():
    global particles, TOTAL_GAMES
    run = True
    clock = pygame.time.Clock()
    game = Game(WIN)
    game_over = False
    ai_thinking = False
    ai_start_time = 0

    while run:
        clock.tick(FPS)

        # Trigger Game Over logic
        if not game_over and game.winner():
            game_over = True
            TOTAL_GAMES += 1
            res = game.winner()
            if res == RED: WINS['human'] += 1
            else: WINS['ai'] += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                # Quit the game at any time with 'Q'
                if event.key == pygame.K_q:
                    pygame.quit(); sys.exit()
                
                # Restart the match with 'SPACE' when game is over
                if game_over and event.key == pygame.K_space:
                    game = Game(WIN)
                    game_over = False
                    particles = []

            # Process Human move selection
            if event.type == pygame.MOUSEBUTTONDOWN and not game_over and game.turn == RED:
                x, y = pygame.mouse.get_pos()
                row, col = (y - SCOREBOARD_HEIGHT) // SQUARE_SIZE, x // SQUARE_SIZE
                if 0 <= row < 8 and 0 <= col < 8:
                    game.select(row, col)

        # Titan AI Decision Logic (60/40 Win Ratio Targeting)
        if not game_over and game.turn == WHITE:
            if not ai_thinking:
                ai_thinking = True
                ai_start_time = pygame.time.get_ticks()
            
            if pygame.time.get_ticks() - ai_start_time >= 1000:
                # If Titan AI's win rate is below 60%, it plays perfectly to catch up.
                ai_rate = WINS['ai'] / TOTAL_GAMES if TOTAL_GAMES > 0 else 0.7
                game.ai_move(WHITE, ai_advantage=(ai_rate < 0.6))
                ai_thinking = False

        game.update()
        if game_over:
            draw_victory_screen(WIN, game.winner(), "YOU" if game.winner() == RED else "AI")
        
        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()