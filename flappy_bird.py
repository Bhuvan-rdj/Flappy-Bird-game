import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# Game variables
GRAVITY = 0.5
JUMP_STRENGTH = -8
PIPE_WIDTH = 60
PIPE_GAP = 150
PIPE_SPEED = 3

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 30
        self.velocity = 0
        
    def jump(self):
        self.velocity = JUMP_STRENGTH
        
    def update(self):
        # Apply gravity
        self.velocity += GRAVITY
        self.y += self.velocity
        
    def draw(self, screen):
        pygame.draw.rect(screen, YELLOW, (self.x, self.y, self.width, self.height))
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = PIPE_WIDTH
        self.gap_y = random.randint(100, SCREEN_HEIGHT - PIPE_GAP - 100)
        self.top_height = self.gap_y
        self.bottom_y = self.gap_y + PIPE_GAP
        self.bottom_height = SCREEN_HEIGHT - self.bottom_y
        
    def update(self):
        self.x -= PIPE_SPEED
        
    def draw(self, screen):
        # Draw top pipe
        pygame.draw.rect(screen, GREEN, (self.x, 0, self.width, self.top_height))
        # Draw bottom pipe
        pygame.draw.rect(screen, GREEN, (self.x, self.bottom_y, self.width, self.bottom_height))
        
    def get_top_rect(self):
        return pygame.Rect(self.x, 0, self.width, self.top_height)
        
    def get_bottom_rect(self):
        return pygame.Rect(self.x, self.bottom_y, self.width, self.bottom_height)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.reset_game()
        
    def reset_game(self):
        self.bird = Bird(100, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.font = pygame.font.Font(None, 36)
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_over:
                        self.reset_game()
                    else:
                        self.bird.jump()
        return True
        
    def update(self):
        if not self.game_over:
            # Update bird
            self.bird.update()
            
            # Check if bird hits ground or ceiling
            if self.bird.y + self.bird.height >= SCREEN_HEIGHT or self.bird.y <= 0:
                self.game_over = True
                
            # Update pipes
            for pipe in self.pipes:
                pipe.update()
                
            # Remove pipes that are off screen
            self.pipes = [pipe for pipe in self.pipes if pipe.x + pipe.width > -50]
            
            # Add new pipes
            if not self.pipes or self.pipes[-1].x < SCREEN_WIDTH - 200:
                self.pipes.append(Pipe(SCREEN_WIDTH))
                
            # Check collisions
            bird_rect = self.bird.get_rect()
            for pipe in self.pipes:
                if bird_rect.colliderect(pipe.get_top_rect()) or bird_rect.colliderect(pipe.get_bottom_rect()):
                    self.game_over = True
                    
            # Update score
            for pipe in self.pipes:
                if pipe.x + pipe.width < self.bird.x and not hasattr(pipe, 'scored'):
                    self.score += 1
                    pipe.scored = True
                    
    def draw(self):
        self.screen.fill(BLUE)  # Sky background
        
        # Draw bird
        self.bird.draw(self.screen)
        
        # Draw pipes
        for pipe in self.pipes:
            pipe.draw(self.screen)
            
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Draw game over screen
        if self.game_over:
            game_over_text = self.font.render("GAME OVER", True, RED)
            restart_text = self.font.render("Press SPACE to restart", True, WHITE)
            
            game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
            
            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(restart_text, restart_rect)
            
        pygame.display.flip()
        
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
