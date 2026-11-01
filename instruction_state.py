import pygame
from base_state import GameState

class InstructionsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.mid_x = self.game.MENU_WIDTH // 2
        self.mid_y = self.game.MENU_HEIGHT // 2
        self.bg = pygame.image.load("assets/bg_screen.png")
        self.panel_img = pygame.image.load("assets/panel_large.png")
        self.bullet_img = pygame.image.load("assets/pacgum.png")
        self.panel_x = self.mid_x - self.panel_img.get_width() // 2
        self.panel_y = self.mid_y - self.panel_img.get_height() // 2 + 40

        self.instructions_text = {
            "CONTROLS": [
                "Arrow keys or WASD: move Pac-Man",
                "SPACE: pause / resume",
                "ESC: back to the menu"
            ],
            "GOAL": [
                "Eat every pacgum to clear the level",
                "Beat the timer: 90 seconds per level",
                "Clear all 10 levels to win"
            ],
            "GHOSTS": [
                "4 ghosts hunt you from the corners",
                "Touching one costs you 1 of 3 lives",
                "Super-pacgum: ghosts turn edible and flee",
                "Eaten ghosts respawn in their corner"
            ],
            "SCORING": [
                "Pacgum +10 | Super-pacgum +50",
                "Edible ghost +200",
                "Score and lives carry over each level"
            ],
            "GAME OVER": [
                "Lose all lives and the run ends",
                "Enter your name (10 chars) to save it"
            ]
        }

    def handle_action(self, action):
        if action.type == pygame.KEYDOWN and action.key == pygame.K_ESCAPE:
            self.game.change_state("MENU")

    def draw(self, surface):
        surface.fill((0, 0, 0))  # Clear the screen with black
        surface.blit(self.bg, (0, 0))
        text = pygame.image.load("assets/title_instructions.png")
        text_pos = (self.mid_x - text.get_width() // 2, self.mid_y // 16)
        surface.blit(text, text_pos)
        surface.blit(self.panel_img, (self.panel_x, self.panel_y))

        self.draw_text(surface, "CONTROLS", x_offset=40, y_offset=30, color=(255, 255, 0), f_size=33)
        self.draw_text(surface, "GOAL", x_offset=40, y_offset=150, color=(255, 255, 0), f_size=33)
        self.draw_text(surface, "GHOSTS", x_offset=40, y_offset=270, color=(255, 255, 0), f_size=33)
        self.draw_text(surface, "SCORING", x_offset=40, y_offset=415, color=(255, 255, 0), f_size=33)
        self.draw_text(surface, "GAME OVER", x_offset=40, y_offset=535, color=(255, 255, 0), f_size=33)


        for i, line in enumerate(self.instructions_text["CONTROLS"]):
            x_offset = 35
            y_offset = i * 27 + 55
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GOAL"]):
            x_offset = 35
            y_offset = i * 27 + 175
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GHOSTS"]):
            x_offset = 35
            y_offset = i * 27 + 295
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["SCORING"]):
            x_offset = 35
            y_offset = i * 27 + 440
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GAME OVER"]):
            x_offset = 35
            y_offset = i * 27 + 560
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

    def draw_text(self, surface, text_line, x_offset=0, y_offset=0, color=(255, 255, 255), f_size=26):
        x_offset += self.panel_x
        y_offset += self.panel_y
        font = pygame.font.Font(None, f_size)
        text_surf = font.render(text_line, True, color)
        surface.blit(text_surf, (x_offset, y_offset))