# Colors
COLOR_BG = (18, 18, 18)        # #121212 Dark Anthracite
COLOR_SNAKE = (57, 255, 20)    # #39FF14 Neon Green
COLOR_FOOD = (255, 49, 49)     # #FF3131 Neon Red
COLOR_TEXT = (255, 255, 255)   # White
COLOR_GRID = (30, 30, 30)      # Slightly lighter for grid lines (optional)

# Dimensions
TILE_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 30
SCREEN_WIDTH = GRID_WIDTH * TILE_SIZE
SCREEN_HEIGHT = GRID_HEIGHT * TILE_SIZE

# Game Settings
FPS = 60
INITIAL_SPEED = 10  # Moves per second (approx)
MAX_SPEED = 25
SPEED_INCREMENT = 0.5

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
