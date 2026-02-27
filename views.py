import arcade
import arcade.gui
import random
from constants import *
from entities import Player, Platform, Trampoline, Coin, Enemy, Particle, Castle
import database


class MainMenuView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_list = arcade.SpriteList()
        bg_sprite = arcade.Sprite("bg_day.png")
        bg_sprite.center_x, bg_sprite.center_y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        self.background_list.append(bg_sprite)

        self.title_text = arcade.Text("ARCADE JUMP", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 80,
                                      arcade.color.BLACK, font_size=40, anchor_x="center")
        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        start_button = arcade.gui.UIFlatButton(text="Начать игру", width=200)
        self.v_box.add(start_button)
        start_button.on_click = self.on_click_start

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=self.v_box, anchor_x="center_x", anchor_y="center_y", align_y=-20)
        self.manager.add(anchor)

    def on_click_start(self, event):
        level_select = LevelSelectView()
        self.window.show_view(level_select)

    def on_show_view(self):
        self.manager.enable()
        database.init_db()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.background_list.draw()
        self.title_text.draw()
        self.manager.draw()


class LevelSelectView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_list = arcade.SpriteList()
        bg_sprite = arcade.Sprite("bg_day.png")
        bg_sprite.center_x, bg_sprite.center_y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        self.background_list.append(bg_sprite)

        self.title_text = arcade.Text("ВЫБЕРИТЕ УРОВЕНЬ", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 150,
                                      arcade.color.BLACK, font_size=30, anchor_x="center")

        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout(space_between=10)

        btn_lvl1 = arcade.gui.UIFlatButton(text="Уровень 1 (День) - 230 очков", width=280)
        btn_lvl2 = arcade.gui.UIFlatButton(text="Уровень 2 (Вечер) - 230 очков", width=280)
        btn_lvl3 = arcade.gui.UIFlatButton(text="Уровень 3 (Ночь) - БОСС (400)", width=280)
        btn_lvl4 = arcade.gui.UIFlatButton(text="Бесконечный режим", width=280)  # Новая кнопка

        btn_lvl1.on_click = lambda event: self.start_level(1)
        btn_lvl2.on_click = lambda event: self.start_level(2)
        btn_lvl3.on_click = lambda event: self.start_level(3)
        btn_lvl4.on_click = lambda event: self.start_level(4)  # Уровень 4 = Бесконечный

        self.v_box.add(btn_lvl1)
        self.v_box.add(btn_lvl2)
        self.v_box.add(btn_lvl3)
        self.v_box.add(btn_lvl4)

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=self.v_box, anchor_x="center_x", anchor_y="center_y", align_y=-20)
        self.manager.add(anchor)

    def start_level(self, level):
        game_view = GameView(level)
        game_view.setup()
        self.window.show_view(game_view)

    def on_show_view(self):
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.background_list.draw()
        self.title_text.draw()
        self.manager.draw()


class LevelCompleteView(arcade.View):
    def __init__(self, score, message="УРОВЕНЬ ПРОЙДЕН!"):
        super().__init__()
        self.victory_sound = arcade.load_sound("victory.wav")
        arcade.play_sound(self.victory_sound)

        self.background_list = arcade.SpriteList()
        bg_sprite = arcade.Sprite("bg_day.png")
        bg_sprite.center_x, bg_sprite.center_y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        self.background_list.append(bg_sprite)

        database.save_score(score)
        self.title_text = arcade.Text(message, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100,
                                      arcade.color.DARK_GREEN, font_size=35, anchor_x="center")
        self.score_text = arcade.Text(f"Набрано очков: {score}", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                                      arcade.color.BLACK, font_size=20, anchor_x="center")

        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        btn_menu = arcade.gui.UIFlatButton(text="В меню уровней", width=200)
        btn_menu.on_click = self.on_click_menu
        self.v_box.add(btn_menu)

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=self.v_box, anchor_x="center_x", anchor_y="center_y", align_y=-40)
        self.manager.add(anchor)

    def on_click_menu(self, event):
        self.window.show_view(LevelSelectView())

    def on_show_view(self):
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.background_list.draw()
        self.title_text.draw()
        self.score_text.draw()
        self.manager.draw()


class GameOverView(arcade.View):
    def __init__(self, score, level):
        super().__init__()
        self.gameover_sound = arcade.load_sound("gameover.wav")
        arcade.play_sound(self.gameover_sound)

        self.background_list = arcade.SpriteList()
        # Для бесконечного режима используем дневной фон
        if level in [1, 4]:
            bg_name = "bg_day.png"
        elif level == 2:
            bg_name = "bg_evening.png"
        else:
            bg_name = "bg_night.png"

        bg_sprite = arcade.Sprite(bg_name)
        bg_sprite.center_x, bg_sprite.center_y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        self.background_list.append(bg_sprite)

        self.score = score
        database.save_score(self.score)
        self.high_score = database.get_high_score()
        self.game_over_text = arcade.Text("GAME OVER", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100,
                                          arcade.color.RED, font_size=50, anchor_x="center")
        self.score_text = arcade.Text(f"Ваш счет: {self.score}", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                                      arcade.color.WHITE, font_size=20, anchor_x="center")
        self.high_score_text = arcade.Text(f"Рекорд: {self.high_score}", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,
                                           arcade.color.YELLOW, font_size=20, anchor_x="center")

        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        restart_button = arcade.gui.UIFlatButton(text="В меню уровней", width=200)
        restart_button.on_click = self.on_click_restart
        self.v_box.add(restart_button)
        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=self.v_box, anchor_x="center_x", anchor_y="center_y", align_y=-60)
        self.manager.add(anchor)

    def on_click_restart(self, event):
        self.window.show_view(LevelSelectView())

    def on_show_view(self):
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.background_list.draw()
        self.game_over_text.draw()
        self.score_text.draw()
        self.high_score_text.draw()
        self.manager.draw()


class GameView(arcade.View):
    def __init__(self, level):
        super().__init__()
        self.level = level
        self.camera = arcade.camera.Camera2D()
        self.ui_camera = arcade.camera.Camera2D()

        self.score_text = arcade.Text("Счет: 0", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 20, bold=True)

        # Меняем текст для бесконечного режима
        level_str = "Бесконечный" if self.level == 4 else str(self.level)
        self.level_text = arcade.Text(f"Уровень: {level_str}", SCREEN_WIDTH - 200, SCREEN_HEIGHT - 30,
                                      arcade.color.WHITE, 20, bold=True)

        self.jump_sound = arcade.load_sound("jump.wav")
        self.coin_sound = arcade.load_sound("coin.wav")
        self.enemy_sound = arcade.load_sound("enemy.wav")  # <--- Новый звук загружен!

        self.background_list = arcade.SpriteList()

        # Настраиваем бесконечный режим (level = 4)
        if self.level in [1, 4]:
            bg_name = "bg_day.png"
            self.target_score = 230 if self.level == 1 else float('inf')  # Для 4 уровня порог недостижим
        elif self.level == 2:
            bg_name = "bg_evening.png"
            self.target_score = 230
        else:
            bg_name = "bg_night.png"
            self.target_score = 400

        bg_sprite = arcade.Sprite(bg_name)
        bg_sprite.center_x, bg_sprite.center_y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        self.background_list.append(bg_sprite)

        self.castle = None

    def setup(self):
        self.player_list = arcade.SpriteList()
        self.player = Player()
        self.player.center_x, self.player.center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        self.player_list.append(self.player)

        self.platforms = arcade.SpriteList()
        self.trampolines = arcade.SpriteList()
        self.coins = arcade.SpriteList()
        self.enemies = arcade.SpriteList()
        self.particles = arcade.SpriteList()
        self.castles = arcade.SpriteList()

        self.score = 0
        self.highest_y = self.player.center_y

        self.camera.position = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.platforms.append(Platform(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))

        for i in range(1, MAX_PLATFORMS):
            self.spawn_platform(i * PLATFORM_GAP)

    def spawn_platform(self, y_pos):
        x = random.randint(50, SCREEN_WIDTH - 50)
        is_moving = random.random() < 0.2
        plat = Platform(x, y_pos, is_moving)
        self.platforms.append(plat)

        chance = random.random()
        if chance < 0.1:
            self.trampolines.append(Trampoline(x, y_pos + 30))
        elif chance < 0.3:
            self.coins.append(Coin(x, y_pos + 50))
        elif chance > 0.9:
            self.enemies.append(Enemy(x, y_pos + 40))

    def on_draw(self):
        self.clear()

        self.ui_camera.use()
        self.background_list.draw()

        self.camera.use()
        self.castles.draw()
        self.platforms.draw()
        self.trampolines.draw()
        self.coins.draw()
        self.enemies.draw()
        self.particles.draw()
        self.player_list.draw()

        self.ui_camera.use()
        self.score_text.text = f"Счет: {self.score}"
        self.score_text.draw()
        self.level_text.draw()

    def on_update(self, delta_time):
        self.player_list.update()
        self.platforms.update()
        self.enemies.update()
        self.particles.update()

        if self.player.center_y > self.highest_y:
            self.score += int((self.player.center_y - self.highest_y) / 10)
            self.highest_y = self.player.center_y

        if self.level in [1, 2] and self.score >= self.target_score:
            self.window.show_view(LevelCompleteView(self.score))

        if self.level == 3 and self.score >= self.target_score and self.castle is None:
            highest_plat_y = max((p.center_y for p in self.platforms), default=self.camera.position[1])
            spawn_y = highest_plat_y + PLATFORM_GAP

            for px in range(0, SCREEN_WIDTH + 150, 100):
                boss_plat = Platform(px, spawn_y)
                self.platforms.append(boss_plat)

            self.castle = Castle(SCREEN_WIDTH // 2, spawn_y + 80)
            self.castles.append(self.castle)

        if self.castle and arcade.check_for_collision(self.player, self.castle):
            self.window.show_view(LevelCompleteView(self.score, message="ИГРА ПРОЙДЕНА!"))

        for coin in arcade.check_for_collision_with_list(self.player, self.coins):
            self.create_particles(coin.center_x, coin.center_y, arcade.color.GOLD, count=15)
            coin.remove_from_sprite_lists()
            self.score += 20
            arcade.play_sound(self.coin_sound)

        if self.player.change_y < 0:
            for enemy in arcade.check_for_collision_with_list(self.player, self.enemies):
                self.create_particles(enemy.center_x, enemy.center_y, arcade.color.RED, count=20)
                enemy.remove_from_sprite_lists()
                self.player.change_y = PLAYER_JUMP_SPEED
                # ИГРАЕМ НОВЫЙ ЗВУК ПРИ УБИЙСТВЕ ВРАГА
                arcade.play_sound(self.enemy_sound)

            if arcade.check_for_collision_with_list(self.player, self.trampolines):
                self.player.change_y = BOUNCE_SPEED
                self.create_particles(self.player.center_x, self.player.bottom, arcade.color.DODGER_BLUE, count=20)
                arcade.play_sound(self.jump_sound)

            if arcade.check_for_collision_with_list(self.player, self.platforms):
                self.player.change_y = PLAYER_JUMP_SPEED
                self.create_particles(self.player.center_x, self.player.bottom, arcade.color.WHITE, count=10)
                arcade.play_sound(self.jump_sound)
        else:
            if arcade.check_for_collision_with_list(self.player, self.enemies):
                self.window.show_view(GameOverView(self.score, self.level))

        target_y = self.player.center_y
        cx, cy = self.camera.position
        if target_y > cy:
            self.camera.position = (cx, cy + (target_y - cy) * 0.1)

        bottom_boundary = self.camera.position[1] - SCREEN_HEIGHT / 2

        for platform in self.platforms:
            if platform.top < bottom_boundary:
                platform.remove_from_sprite_lists()
                if self.castle is None:
                    highest_y = max((p.center_y for p in self.platforms), default=bottom_boundary + SCREEN_HEIGHT)
                    self.spawn_platform(highest_y + random.randint(PLATFORM_GAP - 20, PLATFORM_GAP + 20))

        for lst in [self.trampolines, self.coins, self.enemies]:
            for item in lst:
                if item.top < bottom_boundary:
                    item.remove_from_sprite_lists()

        if self.player.top < bottom_boundary:
            self.window.show_view(GameOverView(self.score, self.level))

    def create_particles(self, x, y, color, count):
        for _ in range(count):
            self.particles.append(Particle(x, y, color=color))

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.player.change_x = -PLAYER_MOVEMENT_SPEED
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.player.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A, arcade.key.RIGHT, arcade.key.D):
            self.player.change_x = 0