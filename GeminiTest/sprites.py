import pygame
import random
from settings import *

class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        # Start in the middle
        self.x = GRID_WIDTH // 2
        self.y = GRID_HEIGHT // 2
        self.dir = RIGHT
        self.next_dir = RIGHT
        # Body list: [head, segment1, segment2]
        # Initial length 3
        self.body = [(self.x, self.y), (self.x - 1, self.y), (self.x - 2, self.y)]
        self.grow_pending = False
        self.input_queue = []  # Input buffering

    def handle_input(self, key):
        # Map keys to directions
        if key == pygame.K_UP:
            new_dir = UP
        elif key == pygame.K_DOWN:
            new_dir = DOWN
        elif key == pygame.K_LEFT:
            new_dir = LEFT
        elif key == pygame.K_RIGHT:
            new_dir = RIGHT
        else:
            return

        # Add to queue if not full (prevent overflow)
        if len(self.input_queue) < 2:
            self.input_queue.append(new_dir)

    def update(self):
        # Process input queue
        if self.input_queue:
            next_move = self.input_queue[0]
            # Check for U-turn against current direction
            if (next_move[0] * -1, next_move[1] * -1) != self.dir:
                self.dir = next_move
                self.input_queue.pop(0)
            else:
                # If invalid move, just remove it to check next one? 
                # Or keep processing? Usually just discard invalid and check next.
                # Simplification: Only pop if we actually change direction or if it's invalid but we want to clear it.
                # Better: Check validity against LAST PROCESSED direction, not current movement if multiple inputs per frame.
                # But here update() is called once per move step.
                self.input_queue.pop(0) 

        # Calculate new head position
        head_x, head_y = self.body[0]
        dx, dy = self.dir
        new_head = (head_x + dx, head_y + dy)

        # Move logic
        self.body.insert(0, new_head)
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False

    def check_collision(self, width, height, wrap_mode=False):
        head = self.body[0]
        x, y = head

        # Wall Collision
        if not wrap_mode:
            if x < 0 or x >= width or y < 0 or y >= height:
                return True
        else:
            # Wrap around logic needs to be applied in update() or here?
            # Better to apply in update() before collision check, or correct it here.
            # Let's correcting in update is better for clean state.
            # But update() just calculates new_head. 
            # We should wrap the new_head in update().
            pass 

        # Self Collision
        if head in self.body[1:]:
            return True
            
        return False

    def wrap_coordinates(self, width, height):
        # Apply wrapping to head
        hx, hy = self.body[0]
        if hx < 0: hx = width - 1
        elif hx >= width: hx = 0
        
        if hy < 0: hy = height - 1
        elif hy >= height: hy = 0
        
        self.body[0] = (hx, hy)

    def draw(self, surface):
        for i, segment in enumerate(self.body):
            x, y = segment
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            
            # Head has slightly different color or effect?
            if i == 0:
                pygame.draw.rect(surface, (200, 255, 200), rect) # Slightly lighter head
            else:
                pygame.draw.rect(surface, COLOR_SNAKE, rect)
            
            # Glow effect (simulated with outline or transparent surface - costly for Python)
            # Simple border for now
            pygame.draw.rect(surface, COLOR_BG, rect, 1)

class Food:
    def __init__(self, snake_body):
        self.randomize_position(snake_body)
    
    def randomize_position(self, snake_body):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.pos = (x, y)
                break
    
    def draw(self, surface):
        x, y = self.pos
        rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(surface, COLOR_FOOD, rect)
        # Inner part
        inner_rect = rect.inflate(-6, -6)
        pygame.draw.rect(surface, (255, 200, 200), inner_rect)
