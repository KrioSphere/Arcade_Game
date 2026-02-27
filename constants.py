import arcade

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
SCREEN_TITLE = "Arcade Jump 3.0 (Mario Style)"

# Физика и кинематика
GRAVITY = 0.6
PLAYER_JUMP_SPEED = 15
PLAYER_MOVEMENT_SPEED = 7
BOUNCE_SPEED = 24

# Настройки генерации уровня
PLATFORM_GAP = 120
MAX_PLATFORMS = 15

# Цвета
TEXT_COLOR = arcade.color.BLACK
# BACKGROUND_COLOR удален, так как теперь используем картинку