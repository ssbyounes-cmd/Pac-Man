import pygame
from base_state import GameState
from uipanel import UIPanel


class ScoreState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.high_scores = []  # Placeholder for high scores, will be populated later
        self.bg = pygame.image.load("assets/bg_screen.png")
        # self.img = pygame.image.load("assets/.png")
        self.panel_img = pygame.image.load("assets/cadre.png")
        self.small_panel = pygame.image.load("assets/score_row.png")
        self.mid_x = self.game.MENU_WIDTH // 2
        self.mid_y = self.game.MENU_HEIGHT // 2

        self.small_panels = []
        for i in range(10): # Assuming you want to display top 10 scores
            panel = UIPanel(self.mid_x // 6 + 30, self.mid_y // 2 + i * 50, self.small_panel)  # Placeholder text
            self.small_panels.append(panel)

    def handle_action(self, action):
        if action.type == pygame.KEYDOWN and action.key == pygame.K_ESCAPE:
            self.game.change_state("MENU")

    def draw(self, surface):
        surface.fill((0, 0, 0))  # Clear the screen with black
        surface.blit(self.bg, (0, 0))
        text = pygame.image.load("assets/title_scores.png")
        text_pos = (self.mid_x - text.get_width() // 2, self.mid_y // 16)
        surface.blit(text, text_pos)
        surface.blit(self.panel_img, (self.mid_x // 6, self.mid_y // 4))
        for i, panel in enumerate(self.small_panels):
            panel.draw(surface)
            panel.draw_text(surface, f"{i+1}.", x_offset=10, y_offset=5)  # Placeholder text
            if not self.high_scores:
                panel.draw_text(surface, f"_______", x_offset=50, y_offset=5)  # Placeholder text
                panel.draw_text(surface, f" 0 pts", x_offset=360, y_offset=5)  # Placeholder text