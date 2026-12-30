# 타이틀 화면 구현

import pygame

from src.ui.button import Button
from src.settings import (
    TITLE,
    VERSION,
    WIDTH,
    HEIGHT,
    WHITE,
    GRAY,
    BACKGROUND_COLOR,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_GAP,
)

class TitleScene:

    def __init__(self, game):
        self.game = game

        # 폰트 설정
        self.title_font = pygame.font.SysFont("malgungothic", 100)
        self.menu_font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

        # 메뉴 버튼 이름
        menu_items = [
            "NEW GAME",
            "LOAD GAME",
            "SETTINGS",
            "EXIT",
        ]

        self.buttons = []

        # 버튼 시작 위치
        start_x = (WIDTH - BUTTON_WIDTH) // 2
        start_y = 320

        # 메뉴 버튼 생성
        for index, text in enumerate(menu_items):
            button = Button(
                start_x,
                start_y + index * (BUTTON_HEIGHT + BUTTON_GAP),
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                text,
                self.menu_font,
            )

            self.buttons.append(button)

    def handle_event(self, event):
        for button in self.buttons:
            if button.is_clicked(event):

                if button.text == "NEW GAME":
                    from src.scenes.story import StoryScene

                    self.game.change_scene(StoryScene(self.game))

                elif button.text == "LOAD GAME":
                    print("Load Game")

                elif button.text == "SETTINGS":
                    print("Settings")

                elif button.text == "EXIT":
                    self.game.running = False

    def update(self):
        pass

    def draw(self, screen):
        # 배경
        screen.fill(BACKGROUND_COLOR)

        # 게임 제목
        title_surface = self.title_font.render(
            TITLE.upper(), True, WHITE
        )

        title_rect = title_surface.get_rect(
            center=(WIDTH // 2, 180)
        )

        screen.blit(title_surface, title_rect)

        # 부 제목
        subtitle_surface = self.small_font.render(
            "A NEW STORY BEGINS", True, GRAY
        )

        subtitle_rect = subtitle_surface.get_rect(
            center=(WIDTH // 2, 240)
        )

        screen.blit(subtitle_surface, subtitle_rect)

        # 메뉴 버튼 출력
        for button in self.buttons:
            button.draw(screen)

        # 게임 버전 출력
        version_surface = self.small_font.render(
            f"Version {VERSION}", True, GRAY
        )

        version_rect = version_surface.get_rect(
            center=(WIDTH // 2, HEIGHT - 30)
        )

        screen.blit(version_surface, version_rect)
