import pygame
from button import button
from base_state import GameState

class InstructionsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.mid_x = self.game.MENU_WIDTH // 2
        self.mid_y = self.game.MENU_HEIGHT // 2
        self.title = pygame.image.load("assets/title_instructions.png")
        self.bg = pygame.image.load("assets/bg_screen.png")
        self.panel_img = pygame.image.load("assets/panel_large.png")
        self.bullet_img = pygame.image.load("assets/pacgum.png")
        self.back = pygame.image.load("assets/arrow_back.png")
        self.back_hover = pygame.image.load("assets/arrow_back_hover.png")
        self.panel_x = self.mid_x - self.panel_img.get_width() // 2
        self.panel_y = self.mid_y - self.panel_img.get_height() // 2 + 40
        self.font = pygame.font.Font(None, 26)  # Default font and size
        self.font_large = pygame.font.Font(None, 33)  # Larger font for section titles
        
        self.back_button = button(20, 20, self.back, self.back_hover, "")

        self.instructions_text = {
            "CONTROLS": [
                "Arrow keys or WASD: move Pac-Man",
                "SPACE: pause / resume",
                "ESC: back to the menu",
                "CHEAT: 'N' next level, 'H' become invisible, 'G' gain\n"
                "1 life, 'F' stop ghosts, 'S' increase speed" 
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
        if action.type == pygame.MOUSEBUTTONDOWN and action.button == 1:
            if self.back_button.is_clicked(action):
                self.game.change_state("MENU")

    def draw(self, surface):
        surface.fill((0, 0, 0))  # Clear the screen with black
        surface.blit(self.bg, (0, 0))

        text_pos = (self.mid_x - self.title.get_width() // 2, self.mid_y // 16)
        surface.blit(self.title, text_pos)
        self.back_button.draw(surface)
        surface.blit(self.panel_img, (self.panel_x, self.panel_y))

        self.draw_text(surface, "CONTROLS", x_offset=40, y_offset=35, color=(255, 255, 0))
        self.draw_text(surface, "GOAL", x_offset=40, y_offset=190, color=(255, 255, 0))
        self.draw_text(surface, "GHOSTS", x_offset=40, y_offset=300, color=(255, 255, 0))
        self.draw_text(surface, "SCORING", x_offset=40, y_offset=440, color=(255, 255, 0))
        self.draw_text(surface, "GAME OVER", x_offset=40, y_offset=560, color=(255, 255, 0))


        for i, line in enumerate(self.instructions_text["CONTROLS"]):
            x_offset = 35
            y_offset = i * 27 + 55
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GOAL"]):
            x_offset = 35
            y_offset = i * 27 + 210
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GHOSTS"]):
            x_offset = 35
            y_offset = i * 27 + 320
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["SCORING"]):
            x_offset = 35
            y_offset = i * 27 + 460
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

        for i, line in enumerate(self.instructions_text["GAME OVER"]):
            x_offset = 35
            y_offset = i * 27 + 580
            surface.blit(self.bullet_img, (x_offset + self.panel_x, y_offset + self.panel_y))
            self.draw_text(surface, line, x_offset + 35, y_offset + 5)

    def draw_text(self, surface, text_line, x_offset=0, y_offset=0, color=(255, 255, 255)):
        x_offset += self.panel_x
        y_offset += self.panel_y
        font = self.font_large if text_line in self.instructions_text else self.font
        text_surf = font.render(text_line, True, color)
        surface.blit(text_surf, (x_offset, y_offset))