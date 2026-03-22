import pygame
import sys
from settings import *
from sprites import Snake, Food

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Neon Snake")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 24)
        
        self.snake = Snake()
        self.food = Food(self.snake.body)
        
        self.score = 0
        self.wrap_mode = False # Start with Classic Mode
        
        # Speed control
        self.move_event = pygame.USEREVENT + 1
        self.speed = INITIAL_SPEED # Moves per second
        self.update_speed()

        self.running = True
        self.game_over = False

    def update_speed(self):
        # Calculate delay in milliseconds
        delay = int(1000 / self.speed)
        pygame.time.set_timer(self.move_event, delay)

    def reset_game(self):
        self.snake.reset()
        self.food.randomize_position(self.snake.body)
        self.score = 0
        self.speed = INITIAL_SPEED
        self.update_speed()
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r and self.game_over:
                    self.reset_game()
                elif event.key == pygame.K_m: # Toggle Wall Mode
                    self.wrap_mode = not self.wrap_mode
                    print(f"Wrap Mode: {self.wrap_mode}")
                
                if not self.game_over:
                    self.snake.handle_input(event.key)
            
            if event.type == self.move_event and not self.game_over:
                self.update_game()

    def update_game(self):
        self.snake.update()
        
        # Check Wall Collision / Wrap
        if self.wrap_mode:
            # Check if out of bounds and wrap
            head = self.snake.body[0]
            if head[0] < 0 or head[0] >= GRID_WIDTH or head[1] < 0 or head[1] >= GRID_HEIGHT:
                self.snake.wrap_coordinates(GRID_WIDTH, GRID_HEIGHT)
        
        # Check Collisions (Wall or Self)
        if self.snake.check_collision(GRID_WIDTH, GRID_HEIGHT, self.wrap_mode):
            self.game_over = True
            return

        # Check Food Collision
        if self.snake.body[0] == self.food.pos:
            self.snake.grow_pending = True
            self.score += 1
            self.food.randomize_position(self.snake.body)
            
            # Increase Speed
            if self.speed < MAX_SPEED:
                self.speed += SPEED_INCREMENT
                self.update_speed()

    def draw_grid(self):
        for x in range(0, SCREEN_WIDTH, TILE_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, TILE_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (SCREEN_WIDTH, y))

    def draw(self):
        self.screen.fill(COLOR_BG)
        # self.draw_grid() # Optional, can look busy
        
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        # UI
        score_surf = self.font.render(f"Score: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_surf, (10, 10))
        
        mode_text = "Wrap: ON" if self.wrap_mode else "Wrap: OFF"
        mode_surf = self.font.render(mode_text, True, COLOR_TEXT)
        self.screen.blit(mode_surf, (SCREEN_WIDTH - 150, 10))

        if self.game_over:
            over_surf = self.font.render("GAME OVER - Press R to Restart", True, COLOR_TEXT)
            rect = over_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(over_surf, rect)

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.draw()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = Game()
    game.run()
