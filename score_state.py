import pygame
from button import button
from base_state import GameState
from uipanel import UIPanel


class ScoreState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.high_scores = []  # Placeholder for high scores, will be populated later
        self.title = pygame.image.load("assets/title_scores.png")
        self.bg = pygame.image.load("assets/bg_screen.png")
        self.panel_img = pygame.image.load("assets/cadre.png")
        self.small_panel = pygame.image.load("assets/score_row.png")
        self.back = pygame.image.load("assets/arrow_back.png")
        self.back_hover = pygame.image.load("assets/arrow_back_hover.png")
        self.mid_x = self.game.MENU_WIDTH // 2
        self.mid_y = self.game.MENU_HEIGHT // 2
        
        self.back_button = button(20, 20, self.back, self.back_hover, "")

        self.small_panels = []
        for i in range(10): # Assuming you want to display top 10 scores
            panel = UIPanel(self.mid_x // 6 + 30, self.mid_y // 2 + i * 50, self.small_panel)  # Placeholder text
            self.small_panels.append(panel)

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
        surface.blit(self.panel_img, (self.mid_x // 6, self.mid_y // 4))
        self.back_button.draw(surface)
        for i, panel in enumerate(self.small_panels):
            panel.draw(surface)
            panel.draw_text(surface, f"{i+1}.", x_offset=10, y_offset=5)  # Placeholder text
            if not self.high_scores:
                panel.draw_text(surface, f"_______", x_offset=50, y_offset=5)  # Placeholder text
                panel.draw_text(surface, f" 0 pts", x_offset=360, y_offset=5)  # Placeholder text