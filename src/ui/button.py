import pygame

from src.settings import (
    WHITE,
    BUTTON_COLOR,
    BUTTON_HOVER_COLOR,
    BUTTON_BORDER_COLOR,
    BUTTON_RADIUS,
)

class Button:

    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font

    def is_hovered(self):
        mouse_pos = pygame.mouse.get_pos()

        return self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                return self.rect.collidepoint(event.pos)

        return False

    def draw(self, screen):
        # 마우스 위치에 따른 버튼 색상 변경
        color = (
            BUTTON_HOVER_COLOR
            if self.is_hovered()
            else BUTTON_COLOR
        )

        # 버튼 배경
        pygame.draw.rect(
            screen,
            color,
            self.rect,
            border_radius=BUTTON_RADIUS,
        )

        # 버튼 테두리
        pygame.draw.rect(
            screen,
            BUTTON_BORDER_COLOR,
            self.rect,
            width=1,
            border_radius=BUTTON_RADIUS
        )

        # 버튼 텍스트
        text_surface = self.font.render(
            self.text, True, WHITE
        )

        text_rect = text_surface.get_rect(
            center=self.rect.center
        )

        screen.blit(text_surface, text_rect)