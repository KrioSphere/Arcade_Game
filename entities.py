import arcade
import random
from constants import *

class Particle(arcade.SpriteSolidColor):
    """Улучшенная система частиц с поддержкой разных цветов"""
    def __init__(self, x, y, color=arcade.color.WHITE):
        super().__init__(width=8, height=8, color=color)
        self.center_x = x
        self.center_y = y
        # Разлет частиц во все стороны
        self.change_x = random.uniform(-3, 3)
        self.change_y = random.uniform(-1, 4)
        self.alpha = 255

    def update(self, delta_time=1/60):
        self.center_x += self.change_x
        self.center_y += self.change_y
        self.alpha -= 10
        if self.alpha <= 0:
            self.remove_from_sprite_lists()

class Player(arcade.Sprite):
    def __init__(self):
        super().__init__("player.png")
        self.change_y = 0

    def update(self, delta_time=1/60):
        self.change_y -= GRAVITY
        self.center_y += self.change_y
        self.center_x += self.change_x

        if self.left > SCREEN_WIDTH:
            self.right = 0
        elif self.right < 0:
            self.left = SCREEN_WIDTH

class Platform(arcade.Sprite):
    def __init__(self, x, y, is_moving=False):
        super().__init__("platform.png")
        self.center_x = x
        self.center_y = y
        self.is_moving = is_moving
        if self.is_moving:
            self.change_x = random.choice([-2, 2])

    def update(self, delta_time=1/60):
        self.center_x += self.change_x
        if self.is_moving:
            if self.left < 0 or self.right > SCREEN_WIDTH:
                self.change_x *= -1

class Trampoline(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__("trampoline.png")
        self.center_x = x
        self.center_y = y

class Coin(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__("coin.png")
        self.center_x = x
        self.center_y = y

class Enemy(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__("enemy.png")
        self.center_x = x
        self.center_y = y
        self.change_x = random.choice([-3, 3])

    def update(self, delta_time=1/60):
        self.center_x += self.change_x
        if self.left < 0 or self.right > SCREEN_WIDTH:
            self.change_x *= -1

class Castle(arcade.Sprite):
    """Финальный замок для 3 уровня"""
    def __init__(self, x, y):
        super().__init__("castle.png")
        self.center_x = x
        self.center_y = y