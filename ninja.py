import pygame
import random
import math
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ninja Adventure")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
DARK_RED = (139, 0, 0)
GRAY = (100, 100, 100)
LIGHT_GRAY = (200, 200, 200)
BROWN = (139, 69, 19)
LIGHT_BROWN = (205, 133, 63)
PINK = (255, 192, 203)
DARK_PINK = (199, 21, 133)
BLUE = (0, 0, 139)
LIGHT_BLUE = (135, 206, 250)

# Clock for controlling frame rate
clock = pygame.time.Clock()
FPS = 60

# Game variables
score = 0
game_over = False

# Background with ancient Japanese city
class Background:
    def __init__(self):
        self.scroll = 0
        self.scroll_speed = 1
        self.width = SCREEN_WIDTH
        self.height = SCREEN_HEIGHT
        
    def draw(self):
        # Draw sky
        screen.fill(LIGHT_BLUE)
        
        # Draw distant mountains
        for i in range(5):
            pygame.draw.polygon(screen, GRAY, [
                (i * 200 - self.scroll // 2 % 800, 400),
                (i * 200 + 100 - self.scroll // 2 % 800, 250),
                (i * 200 + 200 - self.scroll // 2 % 800, 400)
            ])
        
        # Draw buildings (traditional Japanese houses)
        for i in range(10):
            # Building base
            pygame.draw.rect(screen, BROWN, (i * 150 - self.scroll % 1200, 350, 100, 150))
            # Roof
            pygame.draw.polygon(screen, DARK_RED, [
                (i * 150 - 10 - self.scroll % 1200, 350),
                (i * 150 + 50 - self.scroll % 1200, 300),
                (i * 150 + 110 - self.scroll % 1200, 350)
            ])
            # Windows
            pygame.draw.rect(screen, LIGHT_BLUE, (i * 150 + 20 - self.scroll % 1200, 380, 20, 30))
            pygame.draw.rect(screen, LIGHT_BLUE, (i * 150 + 60 - self.scroll % 1200, 380, 20, 30))
            # Door
            pygame.draw.rect(screen, LIGHT_BROWN, (i * 150 + 40 - self.scroll % 1200, 420, 20, 80))
        
        # Draw ground
        pygame.draw.rect(screen, LIGHT_BROWN, (0, 500, SCREEN_WIDTH, 100))
        
    def update(self):
        self.scroll += self.scroll_speed
        if self.scroll > 1200:
            self.scroll = 0

# Cherry Blossom particles
class CherryBlossom:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(-100, 0)
        self.speed = random.uniform(1, 3)
        self.size = random.randint(5, 10)
        self.color = random.choice([PINK, (255, 240, 245), (255, 218, 185)])
        self.swing_factor = random.uniform(0.5, 2.0)
        
    def update(self):
        self.y += self.speed
        self.x += math.sin(self.y * 0.05 * self.swing_factor) * 1.5
        
        if self.y > SCREEN_HEIGHT:
            self.y = random.randint(-100, 0)
            self.x = random.randint(0, SCREEN_WIDTH)
            
    def draw(self):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)
        # Draw a small darker center for the blossom
        pygame.draw.circle(screen, DARK_PINK, (int(self.x), int(self.y)), self.size // 3)

# Ninja character
class Ninja:
    def __init__(self):
        self.x = 100
        self.y = 450
        self.width = 50
        self.height = 70
        self.speed = 5
        self.jumping = False
        self.jump_vel = 0
        self.jump_height = 15
        self.gravity = 0.8
        self.animation_count = 0
        self.facing_right = True
        self.attack_animation = False
        self.attack_count = 0
        self.scarf_length = 0
        self.scarf_max_length = 20
        
    def draw(self):
        # Draw body (black clothing)
        pygame.draw.rect(screen, BLACK, (self.x, self.y, self.width, self.height))
        
        # Draw white belt
        pygame.draw.rect(screen, WHITE, (self.x, self.y + 40, self.width, 10))
        
        # Draw head
        pygame.draw.rect(screen, BLACK, (self.x + 10, self.y - 20, 30, 20))
        
        # Draw eyes (white)
        pygame.draw.rect(screen, WHITE, (self.x + 15, self.y - 15, 5, 5))
        pygame.draw.rect(screen, WHITE, (self.x + 30, self.y - 15, 5, 5))
        
        # Draw legs
        pygame.draw.rect(screen, BLACK, (self.x + 5, self.y + 70, 15, 30))
        pygame.draw.rect(screen, BLACK, (self.x + 30, self.y + 70, 15, 30))
        
        # Draw scarf (animated)
        if self.facing_right:
            for i in range(self.scarf_length):
                pygame.draw.rect(screen, WHITE, 
                                (self.x + self.width + i*2, 
                                 self.y + 10 + math.sin(pygame.time.get_ticks() * 0.01 + i*0.5) * 3, 
                                 2, 5))
        else:
            for i in range(self.scarf_length):
                pygame.draw.rect(screen, WHITE, 
                                (self.x - 2 - i*2, 
                                 self.y + 10 + math.sin(pygame.time.get_ticks() * 0.01 + i*0.5) * 3, 
                                 2, 5))
        
        # Draw weapon if attacking
        if self.attack_animation:
            if self.facing_right:
                pygame.draw.rect(screen, GRAY, (self.x + self.width, self.y + 20, 30, 5))
            else:
                pygame.draw.rect(screen, GRAY, (self.x - 30, self.y + 20, 30, 5))
    
    def update(self, keys):
        # Movement
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
            self.facing_right = False
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
            self.facing_right = True
            
        # Jumping
        if not self.jumping:
            if keys[pygame.K_SPACE]:
                self.jumping = True
                self.jump_vel = -self.jump_height
        else:
            self.y += self.jump_vel
            self.jump_vel += self.gravity
            
            if self.y > 450:
                self.y = 450
                self.jumping = False
                self.jump_vel = 0
        
        # Boundary check
        if self.x < 0:
            self.x = 0
        if self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
        # Attack animation
        if keys[pygame.K_z]:
            self.attack_animation = True
            self.attack_count = 10
        else:
            if self.attack_count > 0:
                self.attack_count -= 1
            else:
                self.attack_animation = False
                
        # Scarf animation
        self.scarf_length = int(self.scarf_max_length * (1 + math.sin(pygame.time.get_ticks() * 0.005)) / 2)

# Enemy class
class Enemy:
    def __init__(self, x):
        self.x = x
        self.y = 450
        self.width = 50
        self.height = 70
        self.speed = random.randint(1, 3)
        self.health = 3
        self.animation_count = 0
        
    def draw(self):
        # Draw body (red for enemies)
        pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))
        
        # Draw head
        pygame.draw.rect(screen, RED, (self.x + 10, self.y - 20, 30, 20))
        
        # Draw eyes (white)
        pygame.draw.rect(screen, WHITE, (self.x + 15, self.y - 15, 5, 5))
        pygame.draw.rect(screen, WHITE, (self.x + 30, self.y - 15, 5, 5))
        
        # Draw legs
        pygame.draw.rect(screen, RED, (self.x + 5, self.y + 70, 15, 30))
        pygame.draw.rect(screen, RED, (self.x + 30, self.y + 70, 15, 30))
        
    def update(self):
        self.x -= self.speed
        if self.x < -self.width:
            self.x = SCREEN_WIDTH + random.randint(0, 100)
            self.speed = random.randint(1, 3)
            
        # Simple animation
        self.animation_count += 1

# Create game objects
background = Background()
ninja = Ninja()
cherry_blossoms = [CherryBlossom() for _ in range(50)]
enemies = [Enemy(SCREEN_WIDTH + i * 200) for i in range(5)]

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if game_over and event.key == pygame.K_r:
                # Reset game
                game_over = False
                score = 0
                ninja = Ninja()
                enemies = [Enemy(SCREEN_WIDTH + i * 200) for i in range(5)]
    
    if not game_over:
        # Get key presses
        keys = pygame.key.get_pressed()
        
        # Update game objects
        background.update()
        ninja.update(keys)
        for blossom in cherry_blossoms:
            blossom.update()
        for enemy in enemies:
            enemy.update()
            
        # Check for attacks hitting enemies
        if ninja.attack_animation:
            for enemy in enemies:
                if ninja.facing_right:
                    if (ninja.x + ninja.width < enemy.x + enemy.width and 
                        ninja.x + ninja.width + 30 > enemy.x and
                        ninja.y + 20 < enemy.y + enemy.height and
                        ninja.y + 25 > enemy.y):
                        enemy.health -= 1
                        if enemy.health <= 0:
                            enemy.x = SCREEN_WIDTH + random.randint(0, 100)
                            enemy.health = 3
                            score += 10
                else:
                    if (ninja.x > enemy.x and 
                        ninja.x - 30 < enemy.x + enemy.width and
                        ninja.y + 20 < enemy.y + enemy.height and
                        ninja.y + 25 > enemy.y):
                        enemy.health -= 1
                        if enemy.health <= 0:
                            enemy.x = SCREEN_WIDTH + random.randint(0, 100)
                            enemy.health = 3
                            score += 10
                            
        # Check for collisions with enemies
        for enemy in enemies:
            if (ninja.x < enemy.x + enemy.width and
                ninja.x + ninja.width > enemy.x and
                ninja.y < enemy.y + enemy.height and
                ninja.y + ninja.height > enemy.y):
                game_over = True
    
    # Draw everything
    background.draw()
    
    # Draw cherry blossoms
    for blossom in cherry_blossoms:
        blossom.draw()
    
    # Draw enemies
    for enemy in enemies:
        enemy.draw()
    
    # Draw ninja
    ninja.draw()
    
    # Draw score
    font = pygame.font.SysFont(None, 36)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))
    
    # Draw game over message
    if game_over:
        font = pygame.font.SysFont(None, 72)
        game_over_text = font.render("GAME OVER", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 
                                    SCREEN_HEIGHT // 2 - game_over_text.get_height() // 2))
        
        font = pygame.font.SysFont(None, 36)
        restart_text = font.render("Press R to restart", True, BLACK)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 
                                  SCREEN_HEIGHT // 2 + 50))
    
    # Update display
    pygame.display.flip()
    
    # Control game speed
    clock.tick(FPS)

# Quit pygame
pygame.quit()
sys.exit()