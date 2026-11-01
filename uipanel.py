import pygame

class UIPanel:
    def __init__(self, x, y, bg_image):
        self.bg_image = bg_image
        self.x = x # x position of the panel on the screen, relative to the top-left corner of the window
        self.y = y # y position of the panel on the screen, relative to the top-left corner of the window
        self.text_line = "" # The text to be displayed on the panel

        # Strictly size 16 to maintain MLX hardware equivalency
        self.font = pygame.font.Font(None, 36)

    def draw(self, surface):
        surface.blit(self.bg_image, (self.x, self.y))

    def draw_text(self, surface, text, x_offset=0, y_offset=0):
        # 2. Draw the text on the panel
        self.text_line = text
        text_surf = self.font.render(text, True, (255, 255, 255))
        surface.blit(text_surf, (self.x + x_offset, self.y + y_offset))

    def update_text(self, new_text):
        self.text_line = new_text